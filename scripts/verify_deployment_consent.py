#!/usr/bin/env python3
"""Real-browser check of a DEPLOYED site (preview or production) with advertising consent off.

Manual evidence run, not part of the suite. Nothing is mocked: the deployed files and the real
gtag.js load from the network. Google Analytics and advertising hosts do not resolve in this browser,
so nothing reaches them. Every request the browser starts, including one sent while a page unloads,
is read from Chrome's own network log. A measurement request started after a withdrawal fails the
run. Throwaway Chrome profile. Cookie values are never written out.

  python scripts/verify_deployment_consent.py https://fincrimeradar.org OUT.json
  python scripts/verify_deployment_consent.py PREVIEW_URL OUT.json [--share-env NAME]

--share-env NAME reads the token of a Vercel share link for a protected preview from that environment
variable, so it is not on the command line. It is not written to OUT, and the network log, which
contains it, is deleted.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import tempfile
import time
from pathlib import Path
from urllib.parse import urlsplit

import requests
import websocket

import probe_production_consent  # noqa: F401  (tabs use the real network instead of intercepting it)
import test_cookie_consent_browser as t

MEASUREMENT = ("google-analytics.com", "analytics.google.com")
ADVERTISING = ("fundingchoicesmessages.google.com", "doubleclick.net", "googlesyndication.com", "googleadservices.com",
               "adtrafficquality.google", "adservice.google.com", "2mdn.net")
UNRESOLVED = ",".join(f"MAP {host} ~NOTFOUND" for d in MEASUREMENT + ADVERTISING for host in (d, "*." + d))
PAGE, OTHER = "/aml-guide-part1.html", "/about.html"
DELAYS = (0.1, 0.5, 1, 2, 4, 6)


def under(url: str, domains) -> bool:
    host = urlsplit(url).hostname or ""
    return any(host == d or host.endswith("." + d) for d in domains)


def measurement(url: str) -> bool:
    return under(url, MEASUREMENT) or urlsplit(url).path.endswith("/g/collect")


def names(tab) -> list[str]:
    return [c["name"] for c in tab.call("Network.getAllCookies")["cookies"]]


def click(tab, choice: str) -> float:
    """Open the preferences and choose; returns the browser's time of the click."""
    tab.js("document.querySelector('[data-fcr-consent-open]').click()")
    tab.pump(0.05)
    return tab.js(f"(function(){{var n=Date.now();document.querySelector('[data-fcr-consent=\"{choice}\"]').click();return n}})()") / 1000


def read_netlog(path: Path) -> list[tuple[float, str]]:
    """(epoch seconds, url) for every request the network stack started."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    constants = json.loads(lines[0].rstrip(",") + "}")["constants"]
    offset, start = int(constants["timeTickOffset"]), constants["logEventTypes"]["URL_REQUEST_START_JOB"]
    found = []
    for line in lines[1:]:
        if '"url"' not in line:
            continue
        try:
            event = json.loads(line.rstrip().rstrip(","))
        except json.JSONDecodeError:
            continue
        if isinstance(event, dict) and event.get("type") == start and event.get("params", {}).get("url"):
            found.append(((int(event["time"]) + offset) / 1000, event["params"]["url"]))
    return found


def close_browser(h) -> None:
    """Close Chrome through its own protocol so the network log is flushed."""
    endpoint = requests.get(f"http://127.0.0.1:{h.port}/json/version", timeout=5).json()["webSocketDebuggerUrl"]
    ws = websocket.create_connection(endpoint, timeout=10)
    ws.send(json.dumps({"id": 1, "method": "Browser.close"}))
    h.process.wait(timeout=20)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("site")
    parser.add_argument("out")
    parser.add_argument("--share-env")
    args = parser.parse_args()
    site = args.site.rstrip("/")
    host = urlsplit(site).hostname
    production = host.endswith("fincrimeradar.org")
    share = os.environ[args.share_env] if args.share_env else None
    logdir = Path(tempfile.mkdtemp(prefix="fcr-netlog-"))
    netlog = logdir / "net.json"
    h, req = t.Harness(flags=(f"--host-resolver-rules={UNRESOLVED}", f"--log-net-log={netlog}")), t.require
    withdrawals: list[dict] = []   # label, loaded, clicked, ended
    controls: list[dict] = []      # windows in which a measurement request must appear

    def open_tab(width, clean=True):
        tab = h.tab(width=width, fresh=False)
        if clean:
            tab.call("Network.clearBrowserCookies")
            tab.call("Storage.clearDataForOrigin", {"origin": site, "storageTypes": "all"})
        if share:
            tab.goto(f"{site}{OTHER}?_vercel_share={share}", settle=1)  # sets the access cookie
            if clean:
                tab.call("Storage.clearDataForOrigin", {"origin": site, "storageTypes": "local_storage"})
        return tab

    def returning(width):
        """Accepted on an earlier page view, so the tag holds its next page view before sending it."""
        tab = open_tab(width)
        tab.goto(site + PAGE, settle=2)
        tab.wait_banner(10)  # a build that waits for the consent tool shows it late
        tab.click('[data-fcr-consent="accept"]')
        tab.pump(8)
        tab.call("Page.navigate", {"url": "about:blank"})
        tab.pump(1)
        return tab

    def load(tab, path) -> float:
        loaded = time.time()
        tab.goto(site + path, settle=0)
        return loaded

    def record(label, loaded, clicked):
        withdrawals.append({"label": label, "loaded": loaded, "clicked": clicked, "ended": time.time()})

    try:
        for width, label in ((1280, "desktop"), (390, "mobile")):
            tab = open_tab(width)
            first = time.time()
            tab.goto(site + PAGE, settle=4)
            req(tab.js("!!window.fcrConsent"), f"{label}: the page under test loaded")
            req(tab.js("fetch('/js/site-chrome.js',{cache:'no-store'}).then(r=>r.text()).then(x=>x.includes('var ADS_CONSENT_ENABLED = false;'))"),
                f"{label}: the deployed script is the advertising consent off build")
            req(tab.js("fetch('/js/consent.js',{cache:'no-store'}).then(r=>r.text()).then(x=>x.includes('function blockSending'))"),
                f"{label}: the deployed consent script blocks sending on withdrawal")
            req(tab.banner_visible(), f"{label}: banner on first visit")
            req("FCCDCF" not in names(tab), f"{label}: no FCCDCF before a choice")
            req(tab.js("!document.querySelector('[data-fcr-ad-prefs]') && !!document.querySelector('[data-fcr-consent-open]')"),
                f"{label}: analytics preferences present, advertising privacy link absent")
            req(tab.js("document.documentElement.scrollWidth<=innerWidth"), f"{label}: no horizontal overflow")
            tab.click('[data-fcr-consent="reject"]')
            tab.goto(site + OTHER, settle=8)
            req(tab.js("window.fcrConsent.decision()") == "rejected" and not tab.banner_visible(), f"{label}: rejection persists to the next page")
            req(not any(n.startswith("_ga") for n in names(tab)), f"{label}: rejection sets no analytics cookie")
            record(f"{label}: never accepted", first, first)
            h.close(tab)

            tab = returning(width)
            loaded = load(tab, PAGE)
            tab.pump(9)
            controls.append({"label": f"{label}: returning visitor, no withdrawal", "from": loaded, "to": time.time()})
            h.close(tab)

            for delay in DELAYS if label == "desktop" else (1, 4):
                tab = returning(width)
                loaded = load(tab, PAGE)
                tab.pump(delay)
                clicked = click(tab, "reject")
                tab.js("window.scrollTo(0,document.body.scrollHeight)")
                tab.pump(9)
                req(not any(n.startswith("_ga") for n in names(tab)), f"{label}: {delay}s, analytics cookies removed")
                req(tab.exceptions == [], f"{label}: {delay}s, no script error ({tab.exceptions})")
                record(f"{label}: same tab, {delay}s", loaded, clicked)
                h.close(tab)

                a = returning(width)
                loaded = load(a, PAGE)
                b = open_tab(width, clean=False)
                b.goto(site + OTHER, settle=0)
                a.pump(delay)
                clicked = click(b, "reject")
                a.pump(9)
                b.pump(1)
                req(a.js("window.fcrConsent.decision()") == "rejected", f"{label}: {delay}s, the withdrawal reaches the other tab")
                record(f"{label}: cross tab, {delay}s", loaded, clicked)
                h.close(a)
                h.close(b)

            tab = returning(width)
            loaded = load(tab, PAGE)
            tab.pump(1)
            clicked = click(tab, "reject")
            tab.goto(site + OTHER, settle=9)
            record(f"{label}: withdraw then leave the page", loaded, clicked)
            h.close(tab)

            tab = returning(width)
            held: list[dict] = []
            tab._intercept = held.append  # hold the real tag script, as a slow network would
            tab._send("Fetch.enable", {"patterns": [{"urlPattern": "*googletagmanager.com/gtag/js*"}]})
            loaded = time.time()
            tab.call("Page.navigate", {"url": site + PAGE})
            tab.pump(4)
            req(bool(held), f"{label}: slow tag, the script request is held")
            clicked = click(tab, "reject")
            for params in held:
                tab._send("Fetch.continueRequest", {"requestId": params["requestId"]})
            tab.pump(10)
            record(f"{label}: slow tag", loaded, clicked)
            h.close(tab)

            tab = returning(width)
            load(tab, PAGE)
            tab.pump(1)
            click(tab, "reject")
            click(tab, "accept")
            tab.pump(2)
            loaded = load(tab, OTHER)
            tab.pump(9)
            controls.append({"label": f"{label}: accepted again, next page", "from": loaded, "to": time.time()})
            req(tab.js("window.fcrConsent.decision()") == "accepted", f"{label}: subsequent acceptance is stored")
            h.close(tab)

            for domain in (["." + host.removeprefix("www."), host] if production else [host]):
                tab = open_tab(width)
                for name in ("FCCDCF", "keep_me"):
                    tab.call("Network.setCookie", {"name": name, "value": "test-only", "domain": domain, "path": "/",
                                                   "secure": site.startswith("https"), "expires": time.time() + 86400})
                req("FCCDCF" in names(tab), f"{label}: setup, FCCDCF seeded for {domain}")
                tab.goto(site + PAGE, settle=4)
                req("FCCDCF" not in names(tab) and "keep_me" in names(tab), f"{label}: seeded FCCDCF ({domain}) expired, other cookie kept")
                h.close(tab)

        close_browser(h)
        log = read_netlog(netlog)
        hits = [when for when, url in log if measurement(url)]
        adverts = [url.split("?")[0][:160] for _, url in log if under(url, ADVERTISING)]
        req(any(urlsplit(u).hostname == host for _, u in log), "the network log recorded this site's requests")
        req(not adverts, f"no advertising or consent tool request was started ({adverts[:3]})")
        for item in controls:
            seen = [round(when - item["from"], 1) for when in hits if item["from"] <= when <= item["to"]]
            item["measurementSecondsAfterLoad"] = seen
            req(bool(seen), f"{item['label']}: analytics is sent, so the detector sees it ({seen})")
        for item in withdrawals:
            window = [when for when in hits if item["loaded"] <= when <= item["ended"]]
            item["startedBefore"] = sum(when < item["clicked"] for when in window)
            item["startedAfter"] = [round(when - item["clicked"], 2) for when in window if when >= item["clicked"]]
            req(not item["startedAfter"], f"{item['label']}: nothing started after withdrawal (before {item['startedBefore']}, after {item['startedAfter']})")
    finally:
        h.stop()
        shutil.rmtree(logdir, ignore_errors=True)
    result = {"site": site, "run": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "fccdcfDomainCookieChecked": production,
              "withdrawals": withdrawals, "controls": controls, "passed": t.PASSES, "failed": t.FAILURES}
    text = json.dumps(result, indent=1)
    Path(args.out).write_text(text.replace(share, "<redacted>") if share else text, encoding="utf-8")
    print(f"{len(t.PASSES)} checks passed, {len(t.FAILURES)} failed")
    raise SystemExit(1 if t.FAILURES else 0)


if __name__ == "__main__":
    main()
