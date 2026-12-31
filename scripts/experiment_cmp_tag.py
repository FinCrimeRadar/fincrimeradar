#!/usr/bin/env python3
"""Isolated experiment: does Google serve its consent message once the AdSense tag is present?

NOT AUTHORISED TO RUN by default. Nothing is deployed: the tag is injected into the live page inside
one throwaway headless browser. No visitor is affected.

Three independent safeguards, any one of which should stop an ad:
  1. Name resolution (Chrome --host-resolver-rules). Only the site, Google's consent tool and
     pagead2.googlesyndication.com resolve. doubleclick.net and every other host do not exist
     in this browser, in every frame and worker, whatever the DevTools layer does.
  2. Request interception (CDP Fetch), default deny. From pagead2 only script files under
     /pagead/js/ and /pagead/managed/js/ pass, so no ad request, impression ping or click URL does.
  3. pauseAdRequests is pinned to 1 before any page script and cannot be set back.
Also: the script adds no ad slot, never calls adsbygoogle.push, and clicks only buttons inside
Google's consent dialog, matched by their exact text.

  python scripts/experiment_cmp_tag.py --selftest
      Offline. Proves safeguards 1 to 3. No request leaves the machine, no Google tag is loaded.
  python scripts/experiment_cmp_tag.py --run OUT.json --authorised-by "NAME"
      The live experiment. Only after the founder has authorised it in writing.
"""
from __future__ import annotations

import argparse
import json
import time
from urllib.parse import urlsplit

import test_cookie_consent_browser as t

SITE = "https://fincrimeradar.org"
PAGE = SITE + "/aml-guide-part1.html"
CLIENT = "ca-pub-1158691611711023"
ALLOWED_HOSTS = ("fincrimeradar.org", "fundingchoicesmessages.google.com")
TAG_HOST = "pagead2.googlesyndication.com"
TAG_PATHS = ("/pagead/js/", "/pagead/managed/js/")
ISOLATION = ("--no-proxy-server", "--block-new-web-contents",  # a system proxy would resolve names itself
             "--disable-site-isolation-trials", "--disable-features=IsolateOrigins,site-per-process")  # frames stay visible to Fetch


def resolver(hosts):
    return "--host-resolver-rules=" + " , ".join(["MAP * ~NOTFOUND"] + [f"EXCLUDE {h}" for h in hosts])


LIVE_FLAGS = (resolver((*ALLOWED_HOSTS, TAG_HOST, "127.0.0.1")), *ISOLATION)
OFFLINE_FLAGS = (resolver(("127.0.0.1",)), *ISOLATION)


def allowed(url: str, resource_type: str, local: bool = False) -> bool:
    parts = urlsplit(url)
    if local and parts.hostname == "127.0.0.1":
        return True
    if parts.scheme != "https" or parts.port not in (None, 443):
        return False
    if parts.hostname in ALLOWED_HOSTS:
        return True
    return parts.hostname == TAG_HOST and resource_type == "Script" and parts.path.startswith(TAG_PATHS) and ".." not in parts.path


PIN = """(function(){
  if (window !== window.top) return;
  var seen = new WeakSet(), current;
  function pin(o){
    if (!o || seen.has(o)) return o;
    try { Object.defineProperty(o,'pauseAdRequests',{get:function(){return 1},set:function(v){if(v!==1)window.__unpauseAttempts=(window.__unpauseAttempts||0)+1},enumerable:true}); seen.add(o); }
    catch(e) { window.__pinFailed = true; }
    return o;
  }
  current = pin([]);
  Object.defineProperty(window,'adsbygoogle',{get:function(){return current},set:function(v){current=pin(v)}});
})();"""

INJECT = """(function(){
  if (window !== window.top || location.hostname !== 'fincrimeradar.org') return;
  function add(){ var s=document.createElement('script'); s.async=true; s.crossOrigin='anonymous';
    s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s';
    (document.head||document.documentElement).appendChild(s); }
  if (document.head) add(); else document.addEventListener('DOMContentLoaded', add);
})();""" % CLIENT

STATE = """new Promise(function(res){
 var o={dialog:[].some.call(document.querySelectorAll('.fc-consent-root'),function(e){return !!e.querySelector('button')}),
  buttons:[].map.call(document.querySelectorAll('.fc-consent-root button'),function(b){return b.textContent.trim()}).filter(Boolean),
  paused:(window.adsbygoogle||{}).pauseAdRequests, unpauseAttempts:window.__unpauseAttempts||0, pinFailed:!!window.__pinFailed,
  adSlots:document.querySelectorAll('ins.adsbygoogle').length, cookies:document.cookie.split(';').map(function(c){return c.split('=')[0].trim()}).filter(Boolean)};
 if(typeof window.__tcfapi!=='function')return res(o);
 setTimeout(function(){res(o)},3000);
 window.__tcfapi('addEventListener',2,function(d){o.eventStatus=d.eventStatus||null;o.tcStringLength=(d.tcString||'').length;res(o)});})"""


BaseTab = t.Tab


class Guarded(BaseTab):
    local = False  # true only in the offline self-test

    def __init__(self, *args):
        self.decisions = []
        super().__init__(*args)

    def _intercept(self, params):
        url, kind = params["request"]["url"], params.get("resourceType", "")
        ok = allowed(url, kind, self.local)
        self.decisions.append({"url": url.split("?")[0][:160], "type": kind, "allowed": ok})
        if ok:
            self._send("Fetch.continueRequest", {"requestId": params["requestId"]})
        else:
            self._send("Fetch.failRequest", {"requestId": params["requestId"], "errorReason": "BlockedByClient"})


class Bare(BaseTab):
    """No interception at all, to test the resolver rules on their own."""

    def call(self, method, params=None):
        return {} if method == "Fetch.enable" else super().call(method, params)


def guarded_tab(harness, scripts=()):
    tab = harness.tab(fresh=False, pre="\n".join((PIN, *scripts)))
    tab.call("Network.setBypassServiceWorker", {"bypass": True})
    return tab


def selftest() -> None:
    bad = [("https://googleads.g.doubleclick.net/pagead/ads?x=1", "Fetch"), (f"https://{TAG_HOST}/pagead/ads?x=1", "Script"),
           (f"https://{TAG_HOST}/pagead/gen_204?x=1", "Ping"), (f"https://{TAG_HOST}/pagead/js/x.gif", "Image"),
           (f"https://{TAG_HOST}/pagead/js/../ads", "Script"), ("https://www.google-analytics.com/g/collect", "Fetch"),
           ("https://fincrimeradar.org.evil.example/", "Document"), ("http://fincrimeradar.org/", "Document")]
    for url, kind in bad:
        assert not allowed(url, kind), url
    for url, kind in ((PAGE, "Document"), (f"https://{TAG_HOST}/pagead/js/adsbygoogle.js?client=x", "Script"),
                      (f"https://{TAG_HOST}/pagead/managed/js/adsense/m1/show_ads_impl.js", "Script")):
        assert allowed(url, kind), url

    t.Tab = Guarded
    harness = t.Harness(OFFLINE_FLAGS)
    try:  # safeguards 2 and 3, with every external name unresolvable
        Guarded.local = True
        tab = guarded_tab(harness)
        tab.goto(harness.base + "/privacy.html", settle=1)
        tab.decisions.clear()
        tab.js("""(function(){var a='https://googleads.g.doubleclick.net/pagead/ads',b='https://pagead2.googlesyndication.com/pagead/';
          fetch(a).catch(function(){}); navigator.sendBeacon(b+'gen_204?beacon','x'); new Image().src=b+'ads?img';
          var f=document.createElement('iframe'); f.src=b+'ads?frame'; document.body.appendChild(f);
          var s=document.createElement('script'); s.src=b+'ads?script'; document.head.appendChild(s);})()""")
        tab.pump(3)
        attempted = [d for d in tab.decisions if "doubleclick" in d["url"] or TAG_HOST in d["url"]]
        assert len(attempted) >= 5 and not any(d["allowed"] for d in attempted), attempted
        assert tab.js("window.adsbygoogle.pauseAdRequests=0;window.adsbygoogle.pauseAdRequests") == 1
        assert tab.js("window.adsbygoogle={loaded:true,push:function(){}};window.adsbygoogle.pauseAdRequests=0;window.adsbygoogle.pauseAdRequests") == 1
        assert tab.js("window.__unpauseAttempts") == 2 and not tab.js("!!window.__pinFailed")
        print(f"interception: {len(attempted)} ad requests stopped; pauseAdRequests held at 1")
    finally:
        harness.stop()

    t.Tab = Bare
    harness = t.Harness(LIVE_FLAGS)
    try:  # safeguard 1 alone: the live resolver rules, interception off, only hosts that must not resolve
        tab = harness.tab(fresh=False)
        for host in ("googleads.g.doubleclick.net", "ad.doubleclick.net", "www.googleadservices.com", "tpc.googlesyndication.com"):
            error = tab.call("Page.navigate", {"url": f"https://{host}/"}).get("errorText", "")
            assert "ERR_NAME_NOT_RESOLVED" in error, (host, error)
        print("resolver: ad hosts do not resolve under the live rules")
    finally:
        harness.stop()
    print("self-test passed; no Google ad tag was loaded")


def run(out: str, authorised_by: str) -> None:
    t.Tab = Guarded
    results = {"run": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "authorisedBy": authorised_by, "paths": {}}
    for path, clicks in (("no choice", ()), ("consent", ("Consent",)), ("reject", ("Do not consent",)),
                         ("manage options", ("Manage options", "Confirm choices"))):
        harness = t.Harness(LIVE_FLAGS)  # a new profile for every path
        try:
            tab = guarded_tab(harness, (INJECT,))
            tab.goto(PAGE + "?fc=alwaysshow&fctype=gdpr", settle=10)
            steps = [tab.js(STATE)]
            for label in clicks:
                tab.js("[].filter.call(document.querySelectorAll('.fc-consent-root button'),function(b){return b.textContent.trim()===%s})"
                       ".slice(0,1).forEach(function(b){b.click()})" % json.dumps(label))
                tab.pump(6)
                steps.append(tab.js(STATE))
            results["paths"][path] = {"steps": steps, "requests": tab.decisions}
            assert all(s["paused"] == 1 and not s["pinFailed"] for s in steps), "pause flag not held, stop"
        finally:
            harness.stop()
            with open(out, "w", encoding="utf-8") as handle:
                json.dump(results, handle, indent=1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--selftest", action="store_true")
    mode.add_argument("--run", metavar="OUT.json")
    parser.add_argument("--authorised-by", help="name of the founder who authorised the live run")
    args = parser.parse_args()
    if args.selftest:
        selftest()
    elif not args.authorised_by:
        parser.error("refused: the live run needs founder authorisation (--authorised-by)")
    else:
        run(args.run, args.authorised_by)
