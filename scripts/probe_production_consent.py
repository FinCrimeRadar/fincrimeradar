#!/usr/bin/env python3
"""Real-browser consent matrix against PRODUCTION, with the real Google CMP. Nothing is mocked.

Manual evidence run, not a CI test (it depends on the live site, Google and the runner's region).
The mocked regression suite is scripts/test_cookie_consent_browser.py; a pass there says nothing
about whether Google serves its message.

It reuses that suite's harness (throwaway Chrome profile, PID tracked cleanup) but does not
intercept requests. GA measurement hits are blocked so test visits do not reach the property;
the attempted request is still logged. No AdSense tag is added. Failure scenarios block real
hosts with the browser's own URL blocking.

Usage: python scripts/probe_production_consent.py OUTPUT.json
"""
from __future__ import annotations

import json
import sys
import time
from urllib.parse import urlsplit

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
    def call(self, method, params=None):
        return {} if method == "Fetch.enable" else super().call(method, params)

    def _handle(self, message):
        if message.get("method") == "Network.requestWillBeSent":
            url = message["params"]["request"]["url"]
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


def open_tab(h, width=1280, block=(), pre="", clean=True):
    tab = h.tab(width=width, fresh=False, pre=pre)
    tab.call("Network.setBlockedURLs", {"urls": COLLECT + list(block)})
    if clean:
        tab.call("Network.clearBrowserCookies")
        tab.call("Storage.clearDataForOrigin", {"origin": SITE, "storageTypes": "all"})
    return tab


def main(out):
    results = {"run": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "page": PAGE, "mocked": False}
    h = t.Harness()
    try:
        for label, width in (("desktop", 1280), ("mobile", 390)):
            tab = open_tab(h, width)
            tab.goto(PAGE, settle=7)
            snap(tab, f"1 first visit {label}", results)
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
        other = open_tab(h, clean=False)
        other.goto(SITE + "/knowledge.html", settle=4)
        other.requests.clear()
        tab.click("[data-fcr-consent-open]")
        tab.click('[data-fcr-consent="reject"]')
        tab.pump(2)
        other.pump(3)
        snap(tab, "7 withdrawn in tab A", results)
        snap(other, "8 withdrawal seen in tab B without reload", results)
        tab.goto(PAGE, settle=4)
        snap(tab, "9 reload after withdrawal", results)
        h.close(other)
        h.close(tab)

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
