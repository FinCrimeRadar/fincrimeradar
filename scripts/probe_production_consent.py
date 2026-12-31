#!/usr/bin/env python3
"""Real-browser consent matrix against PRODUCTION, with the real Google CMP. Nothing is mocked.

Manual evidence run, not a CI test (it depends on the live site, Google and the runner's region).
The mocked regression suite is scripts/test_cookie_consent_browser.py; a pass there says nothing
about whether Google serves its message.

It reuses that suite's harness (throwaway Chrome profile, PID tracked cleanup) but does not
intercept requests. GA measurement hits are blocked so test visits do not reach the property;
the attempted request is still logged. Each GA request is recorded with the browser's own
initiation time (CDP wallTime), so it can be placed before or after the withdrawal click however late
the event is read. Identifiers (client, session) are never written out. No AdSense tag is added. Failure scenarios block real
hosts with the browser's own URL blocking.

Usage: python scripts/probe_production_consent.py OUTPUT.json
"""
from __future__ import annotations

import json
import re
import sys
import time
from urllib.parse import parse_qs, unquote, urlsplit

import test_cookie_consent_browser as t

SITE = "https://fincrimeradar.org"
PAGE = SITE + "/aml-guide-part1.html"
COLLECT = ["*google-analytics.com/*collect*", "*analytics.google.com/*", "*.google-analytics.com/g/*"]
ADS = ("adsbygoogle", "googlesyndication", "doubleclick", "googleadservices")
ANALYTICS_HOSTS = ("googletagmanager.com", "google-analytics.com", "analytics.google.com")

STATE = """new Promise(function(res){
 var b=document.getElementById('cookieBanner');
 var o={banner:!!b&&!b.hidden, analytics:window.fcrConsent?window.fcrConsent.decision():'no-consent-js',
  gaDisabled:window['ga-disable-G-FC1VMTE7JH'], cookieNames:document.cookie.split(';').map(function(c){return c.split('=')[0].trim()}).filter(Boolean),
  adPrefsLinkShown:[].some.call(document.querySelectorAll('[data-fcr-ad-prefs]'),function(e){return !e.hidden}),
  googleDialog:[].some.call(document.querySelectorAll('.fc-consent-root,.fc-dialog-container'),function(e){return e.getBoundingClientRect().height>0}),
  adTag:!!document.querySelector('script[src*="adsbygoogle"]'), tcfapi:typeof window.__tcfapi,
  overflowX:document.documentElement.scrollWidth>window.innerWidth};
 if(o.tcfapi!=='function')return res(o);
 var done=function(){res(o)};setTimeout(done,3000);
 window.__tcfapi('ping',2,function(p){o.cmp={cmpId:p.cmpId,cmpStatus:p.cmpStatus,displayStatus:p.displayStatus,gdprApplies:p.gdprApplies};
  window.__tcfapi('addEventListener',2,function(d){o.cmp.eventStatus=d.eventStatus||null;o.cmp.tcStringLength=(d.tcString||'').length;done()});});})"""


class LiveTab(t.Tab):
    def __init__(self, *args, **kwargs):
        self.ga = {}  # requestId -> sanitised GA request; never cleared, unlike self.requests
        super().__init__(*args, **kwargs)

    def call(self, method, params=None):
        return {} if method == "Fetch.enable" else super().call(method, params)

    def _handle(self, message):
        if message.get("method") == "Network.loadingFailed" and message["params"]["requestId"] in self.ga:
            self.ga[message["params"]["requestId"]]["blockedInBrowser"] = message["params"].get("blockedReason")
        elif message.get("method") == "Network.requestWillBeSent":
            params = message["params"]
            url = params["request"]["url"]
            if "google-analytics" in (urlsplit(url).hostname or ""):
                query = parse_qs(urlsplit(url).query)
                events = query.get("en", []) + re.findall(r"(?:^|[&\n])en=([^&\r\n]+)", params["request"].get("postData", ""))
                self.ga[params["requestId"]] = {
                    "initiatedEpoch": params["wallTime"], "endpoint": urlsplit(url).hostname + urlsplit(url).path,
                    "events": events, "gcs": query.get("gcs", [None])[0], "hitSequence": query.get("_s", [None])[0],
                    "documentPath": urlsplit(params.get("documentURL", "")).path, "initiator": params["initiator"]["type"],
                    "blockedInBrowser": None}
            if url.startswith("http"):
                self.requests.append({"t": round(time.monotonic() - self.t0, 3), "url": url, "local": False, "analytics": bool(t.ANALYTICS.search(url))})
        else:
            super()._handle(message)


t.Tab = LiveTab


def third_party(tab):
    out = {}
    for r in tab.requests:
        host = urlsplit(r["url"]).hostname or ""
        if not host.endswith("fincrimeradar.org"):
            out[host] = out.get(host, 0) + 1
    return out


def snap(tab, step, results):
    hosts = third_party(tab)
    results[step] = {
        "state": tab.js(STATE),
        "thirdPartyRequests": hosts,
        "adRequests": [r["url"][:160] for r in tab.requests if any(a in r["url"] for a in ADS)],
        "analyticsRequested": any(h.endswith(ANALYTICS_HOSTS) for h in hosts),
    }
    print(step, json.dumps(results[step]))
    tab.requests.clear()


def ga_since(tab, clicked):
    """Every GA request this tab initiated, timed in seconds from the withdrawal click (negative is before it)."""
    return [dict({k: v for k, v in r.items() if k != "initiatedEpoch"}, secondsFromWithdrawal=round(r["initiatedEpoch"] - clicked, 3))
            for r in sorted(tab.ga.values(), key=lambda r: r["initiatedEpoch"])]


def withdrawal_run(h, pre_wait, results):
    """Accept in two tabs, withdraw in tab A, then keep both busy. Any GA request timed above zero is a failure."""
    a = open_tab(h)
    a.goto(PAGE, settle=3)
    a.click('[data-fcr-consent="accept"]')
    b = open_tab(h, clean=False)
    b.goto(SITE + "/knowledge.html", settle=3)
    a.pump(pre_wait)
    b.pump(1)
    a.click("[data-fcr-consent-open]")
    clicked = a.js("(function(){var n=Date.now();document.querySelector('[data-fcr-consent=\\\"reject\\\"]').click();return n})()") / 1000
    a.pump(15)
    b.pump(15)
    for tab in (a, b):
        tab.js("window.gtag('event','probe_after_withdrawal');scrollTo(0,document.body.scrollHeight)")
    a.pump(8)
    a.goto(SITE + "/about.html", settle=8)
    b.pump(3)
    record = {"preWaitSeconds": pre_wait, "observedSecondsAfterWithdrawal": round(time.time() - clicked)}
    for name, tab in (("tabA", a), ("tabB", b)):
        requests = ga_since(tab, clicked)
        record[name] = {"decision": tab.js("window.fcrConsent.decision()"), "gaRequests": requests,
                        "initiatedAfterWithdrawal": sum(r["secondsFromWithdrawal"] >= 0 for r in requests)}
        h.close(tab)
    print("withdrawal", json.dumps(record))
    results["withdrawalTiming"].append(record)


def cookie_evidence(tab):
    """Attributes of Google's consent cookie, with the UUID redacted."""
    found = []
    for c in tab.call("Network.getAllCookies")["cookies"]:
        if c["name"].startswith("FC"):
            value = re.sub(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", "<uuid>", unquote(c["value"]))
            found.append({"name": c["name"], "domain": c["domain"], "path": c["path"], "secure": c["secure"], "httpOnly": c["httpOnly"],
                          "sameSite": c.get("sameSite"), "session": c["session"], "lifetimeDays": round((c["expires"] - time.time()) / 86400, 1),
                          "valueShape": value})
    return found


def open_tab(h, width=1280, block=(), pre="", clean=True):
    tab = h.tab(width=width, fresh=False, pre=pre)
    tab.call("Network.setBlockedURLs", {"urls": COLLECT + list(block)})
    if clean:
        tab.call("Network.clearBrowserCookies")
        tab.call("Storage.clearDataForOrigin", {"origin": SITE, "storageTypes": "all"})
    return tab


def main(out):
    results = {"run": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "page": PAGE, "mocked": False, "withdrawalTiming": []}
    h = t.Harness()
    try:
        for label, width in (("desktop", 1280), ("mobile", 390)):
            tab = open_tab(h, width)
            tab.goto(PAGE, settle=7)
            snap(tab, f"1 first visit {label}", results)
            results[f"1 first visit {label}"]["consentToolCookies"] = cookie_evidence(tab)
            tab.goto(PAGE + "?fc=alwaysshow&fctype=gdpr", settle=7)
            snap(tab, f"2 forced Google message {label}", results)
            tab.js("(document.querySelector('[data-fcr-ad-prefs]')||{click:function(){}}).click()")
            tab.pump(5)
            snap(tab, f"3 footer Google link clicked {label}", results)
            h.close(tab)

        tab = open_tab(h)
        tab.goto(PAGE, settle=4)
        tab.requests.clear()
        tab.click('[data-fcr-consent="reject"]')
        tab.goto(SITE + "/knowledge.html", settle=4)
        snap(tab, "4 analytics rejected then navigate", results)
        tab.click("[data-fcr-consent-open]")
        tab.click('[data-fcr-consent="accept"]')
        tab.pump(3)
        snap(tab, "5 accepted through Analytics preferences", results)
        tab.goto(PAGE, settle=4)
        snap(tab, "6 accepted persists on navigation", results)
        h.close(tab)
        for pre_wait in (2, 20):
            withdrawal_run(h, pre_wait, results)

        tab = open_tab(h, pre=t.NO_STORAGE)
        tab.goto(PAGE, settle=5)
        snap(tab, "10 localStorage blocked first visit", results)
        tab.click('[data-fcr-consent="reject"]')
        tab.goto(PAGE, settle=5)
        snap(tab, "11 localStorage blocked reload after reject", results)
        h.close(tab)

        tab = open_tab(h)
        try:
            tab.call("Network.setCookieControls", {"enableThirdPartyCookieRestriction": True, "disableThirdPartyCookieMetadata": True, "disableThirdPartyCookieHeuristics": True})
            tab.goto(PAGE, settle=7)
            snap(tab, "12 third party cookies restricted", results)
        except RuntimeError as error:
            results["12 third party cookies restricted"] = {"notRun": str(error)[:200]}
        h.close(tab)

        tab = open_tab(h, block=["*fundingchoicesmessages.google.com*"])
        tab.goto(PAGE, settle=0.1)
        waited = tab.wait_banner(10)
        tab.pump(3)
        snap(tab, "13 Google CMP blocked", results)
        results["13 Google CMP blocked"]["bannerAfterSeconds"] = waited
        h.close(tab)
    finally:
        h.stop()
    with open(out, "w", encoding="utf-8") as handle:
        json.dump(results, handle, indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
