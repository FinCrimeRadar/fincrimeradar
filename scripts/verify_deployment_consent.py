#!/usr/bin/env python3
"""Real-browser check of a DEPLOYED site (preview or production) with advertising consent off.

Manual evidence run, not part of the suite. Nothing is mocked: the deployed files and gtag.js load
from the network. Google Analytics measurement hits and advertising hosts are blocked in the browser,
and attempts are still recorded. Throwaway Chrome profile. Cookie values are never written out.

Known issue, reported as knownIssues and never counted as a pass: gtag.js holds a page view for about
five seconds after load, so withdrawing inside that window still sends it (see BACKLOG.md).

  python scripts/verify_deployment_consent.py https://fincrimeradar.org OUT.json
  python scripts/verify_deployment_consent.py PREVIEW_URL OUT.json --share TOKEN

--share is the token of a Vercel shareable link for a protected preview; it is not written to OUT.
"""
from __future__ import annotations

import argparse
import json
import re
import time
from urllib.parse import urlsplit

import probe_production_consent as probe  # real network tabs (no interception) and GA hit recording
import test_cookie_consent_browser as t

ADS = re.compile(r"fundingchoicesmessages\.google\.com|doubleclick\.net|googlesyndication\.com|googleadservices\.com|"
                 r"adtrafficquality\.google|adservice\.google|2mdn\.net")
BLOCKED = probe.COLLECT + ["*fundingchoicesmessages.google.com/*", "*doubleclick.net/*", "*googlesyndication.com/*", "*googleadservices.com/*"]
PAGE, OTHER = "/aml-guide-part1.html", "/about.html"


def names(tab) -> list[str]:
    return [c["name"] for c in tab.call("Network.getAllCookies")["cookies"]]


def ads(tab) -> list[str]:
    return [r["url"].split("?")[0][:160] for r in tab.requests if ADS.search(urlsplit(r["url"]).hostname or "")]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("site")
    parser.add_argument("out")
    parser.add_argument("--share")
    args = parser.parse_args()
    site = args.site.rstrip("/")
    host = urlsplit(site).hostname
    production = host.endswith("fincrimeradar.org")
    h, req, adverts, known = t.Harness(), t.require, [], []

    def open_tab(width, clean):
        tab = h.tab(width=width, fresh=False)
        tab.call("Network.setBlockedURLs", {"urls": BLOCKED})
        if clean:
            tab.call("Network.clearBrowserCookies")
            tab.call("Storage.clearDataForOrigin", {"origin": site, "storageTypes": "all"})
        if args.share:
            tab.goto(f"{site}{OTHER}?_vercel_share={args.share}", settle=1)  # sets the access cookie
            if clean:
                tab.call("Storage.clearDataForOrigin", {"origin": site, "storageTypes": "local_storage"})
            tab.requests.clear()
            tab.ga.clear()
        return tab

    def close(tab):
        adverts.extend(ads(tab))
        h.close(tab)

    try:
        for width, label in ((1280, "desktop"), (390, "mobile")):
            t0 = open_tab(width, True)
            t0.goto(site + PAGE, settle=4)
            req(t0.js("!!window.fcrConsent"), f"{label}: the page under test loaded")
            req(t0.js("fetch('/js/site-chrome.js',{cache:'no-store'}).then(r=>r.text()).then(x=>x.includes('var ADS_CONSENT_ENABLED = false;'))"),
                f"{label}: the deployed script is the advertising consent off build")
            req(t0.banner_visible(), f"{label}: banner on first visit")
            req(not t0.ga and "FCCDCF" not in names(t0), f"{label}: no analytics hit and no FCCDCF before a choice")
            req(t0.js("!document.querySelector('[data-fcr-ad-prefs]') && !!document.querySelector('[data-fcr-consent-open]')"),
                f"{label}: analytics preferences present, advertising privacy link absent")
            req(t0.js("document.documentElement.scrollWidth<=innerWidth"), f"{label}: no horizontal overflow")

            t0.click('[data-fcr-consent="reject"]')
            t0.goto(site + OTHER, settle=4)
            req(t0.js("window.fcrConsent.decision()") == "rejected" and not t0.banner_visible(), f"{label}: rejection persists to the next page")
            req(not t0.ga and not any(n.startswith("_ga") for n in names(t0)), f"{label}: rejection sends no hit and sets no analytics cookie")
            close(t0)

            a = open_tab(width, True)
            a.goto(site + PAGE, settle=3)
            a.click('[data-fcr-consent="accept"]')
            a.pump(6)
            req(a.js("window.fcrConsent.decision()") == "accepted" and bool(a.ga), f"{label}: acceptance starts analytics (hit attempted, blocked here)")
            req(all(r["blockedInBrowser"] for r in a.ga.values()), f"{label}: every analytics hit was blocked before leaving the browser")
            b = open_tab(width, False)
            b.goto(site + OTHER, settle=8)  # past the tag's send delay; the early window is measured separately below
            req(b.js("window.fcrConsent.decision()") == "accepted" and not b.banner_visible(), f"{label}: acceptance persists in a second tab")
            b.js("document.querySelector('[data-fcr-consent-open]').click()")
            b.pump(0.5)
            clicked = b.js("(function(){var n=Date.now();document.querySelector('[data-fcr-consent=\"reject\"]').click();return n})()") / 1000
            a.pump(4)
            b.pump(2)
            for tab in (a, b):
                tab.js("window.gtag('event','verify_after_withdrawal')")
            a.pump(8)
            b.pump(2)
            req(a.js("window['ga-disable-G-FC1VMTE7JH']===true"), f"{label}: withdrawal in tab B stops analytics in tab A")
            late = [r for tab in (a, b) for r in tab.ga.values() if r["initiatedEpoch"] >= clicked]
            req(not late, f"{label}: no hit after withdrawing once the page view has been sent ({len(late)})")
            req(not any(n.startswith("_ga") for n in names(a)), f"{label}: analytics cookies removed")
            close(a)
            close(b)

            e = open_tab(width, True)
            e.goto(site + PAGE, settle=1)
            e.click('[data-fcr-consent="accept"]')
            e.pump(1)
            e.goto(site + OTHER, settle=1)  # a returning visitor: the tag queues this page view at load
            e.ga.clear()
            e.click("[data-fcr-consent-open]")
            clicked = e.js("(function(){var n=Date.now();document.querySelector('[data-fcr-consent=\"reject\"]').click();return n})()") / 1000
            e.pump(10)
            sent = [f"{label}: {r['events']} sent {r['initiatedEpoch'] - clicked:.1f}s after an early withdrawal" for r in e.ga.values() if r["initiatedEpoch"] >= clicked]
            known.extend(sent)
            close(e)

            for domain in (["." + host.removeprefix("www."), host] if production else [host]):
                c = open_tab(width, True)
                for name in ("FCCDCF", "keep_me"):
                    c.call("Network.setCookie", {"name": name, "value": "test-only", "domain": domain, "path": "/", "secure": site.startswith("https"), "expires": time.time() + 86400})
                req("FCCDCF" in names(c), f"{label}: setup, FCCDCF seeded for {domain}")
                c.goto(site + PAGE, settle=4)
                req("FCCDCF" not in names(c) and "keep_me" in names(c), f"{label}: seeded FCCDCF ({domain}) expired, other cookie kept")
                req(c.exceptions == [], f"{label}: no script error ({c.exceptions})")
                close(c)
        req(not adverts, f"no advertising or consent tool request in any tab ({adverts[:3]})")
    finally:
        h.stop()
    result = {"site": site, "run": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "passed": t.PASSES, "failed": t.FAILURES, "knownIssues": known,
              "fccdcfDomainCookieChecked": production}
    with open(args.out, "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=1)
    for issue in known:
        print("KNOWN ISSUE:", issue)
    print(f"{len(t.PASSES)} checks passed, {len(t.FAILURES)} failed, {len(known)} known issue observations")
    raise SystemExit(1 if t.FAILURES else 0)


if __name__ == "__main__":
    main()
