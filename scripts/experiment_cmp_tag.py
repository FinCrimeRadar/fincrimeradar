#!/usr/bin/env python3
"""Isolated experiment: does Google render its consent message once the AdSense tag is present?

NOT AUTHORISED TO RUN. Nothing is deployed: the tag is injected into the live page inside one
throwaway headless browser. The live mode does ONE render test and clicks nothing.

Safeguards. Neither network layer is sufficient alone, and nothing here claims to be:
  * Name resolution (--host-resolver-rules): only the site, Google's consent tool and
    pagead2.googlesyndication.com resolve. It cannot restrict paths on a host it allows.
  * Request interception (CDP Fetch), default deny, on the browser session and on every page,
    frame and worker session it attaches to. It does not see WebSocket or WebRTC traffic.
  * Abort: any refused request to a Google advertising host, any allowed-list miss on the tag
    host, or any ad slot in the page kills the browser process at once.
  * pauseAdRequests pinned to 1 in the top page before any page script.
Chrome's sandbox and site isolation are left on. The DevTools endpoint is read from the new
profile's own DevToolsActivePort file and the browser process id is checked against ours.

  python scripts/experiment_cmp_tag.py --selftest
      Offline: no external name resolves to an ad or Google host, no Google tag is loaded.
  python scripts/experiment_cmp_tag.py --run OUT.json --authorised-by "NAME"
      The live render test. Only after the founder has authorised it in writing.
"""
from __future__ import annotations

import argparse
import base64
import json
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path
from urllib.parse import urlsplit

import websocket

from test_cookie_consent_browser import CHROME_CANDIDATES, QuietHandler, QuietServer

PAGE = "https://fincrimeradar.org/aml-guide-part1.html"
CLIENT = "ca-pub-1158691611711023"
ALLOWED_HOSTS = ("fincrimeradar.org", "fundingchoicesmessages.google.com")
TAG_HOST = "pagead2.googlesyndication.com"
TAG_PATHS = ("/pagead/js/", "/pagead/managed/js/")
AD_DOMAINS = ("doubleclick.net", "googlesyndication.com", "googleadservices.com", "adtrafficquality.google",
              "2mdn.net", "adservice.google.com")


def resolver(hosts):
    return "--host-resolver-rules=" + " , ".join(["MAP * ~NOTFOUND"] + [f"EXCLUDE {h}" for h in hosts])


LIVE_RULES = resolver((*ALLOWED_HOSTS, TAG_HOST))
OFFLINE_RULES = resolver(("127.0.0.1", "localhost"))


def allowed(url: str, resource_type: str, local: bool = False) -> bool:
    parts = urlsplit(url)
    if local and parts.hostname in ("127.0.0.1", "localhost"):
        return True
    if parts.scheme != "https" or parts.port not in (None, 443):
        return False
    if parts.hostname in ALLOWED_HOSTS:
        return True
    return parts.hostname == TAG_HOST and resource_type == "Script" and parts.path.startswith(TAG_PATHS) and ".." not in parts.path


def is_ad_host(url: str) -> bool:
    host = urlsplit(url).hostname or ""
    return any(host == d or host.endswith("." + d) for d in AD_DOMAINS)


# Runs in every page before its scripts. The binding call is what makes the abort immediate.
WATCH = """(function(){
  var SLOTS='ins.adsbygoogle,.google-auto-placed,iframe[id^="aswift"],iframe[id^="google_ads"],iframe[src*="doubleclick"]';
  new MutationObserver(function(){ if(document.querySelector(SLOTS)) window.fcrAdSlot(String(location.href)); })
    .observe(document,{subtree:true,childList:true});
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
  cookies:document.cookie.split(';').map(function(c){return c.split('=')[0].trim()}).filter(Boolean)};
 if(typeof window.__tcfapi!=='function')return res(o);
 setTimeout(function(){res(o)},3000);
 window.__tcfapi('addEventListener',2,function(d){o.eventStatus=d.eventStatus||null;o.tcStringLength=(d.tcString||'').length;res(o)});})"""


class Abort(Exception):
    pass


class Browser:
    """One disposable Chrome, one browser level DevTools connection, one session per target."""

    def __init__(self, rules: str, scripts: tuple[str, ...], local: bool = False, intercept: bool = True) -> None:
        chrome = next((p for p in CHROME_CANDIDATES if p.exists()), None)
        if not chrome:
            raise RuntimeError("Chrome not found")
        self.local, self.scripts, self.intercept = local, scripts, intercept  # intercept=False: resolver self-test only
        self.decisions, self.targets, self.replies = [], {}, {}
        self.socket, self.mid = None, 0
        self.profile = Path(tempfile.mkdtemp(prefix="fcr-experiment-chrome-"))
        self.process = subprocess.Popen(
            [str(chrome), "--headless=new", "--disable-gpu", "--disable-background-networking", "--disable-component-update",
             "--no-first-run", "--no-proxy-server", "--remote-debugging-port=0", "--remote-allow-origins=http://127.0.0.1",
             f"--user-data-dir={self.profile}", rules, "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            self._connect()
        except BaseException:
            self.stop()
            raise

    def _connect(self) -> None:
        # Port 0 plus the file in our own new profile: no other Chrome can have written it.
        marker = self.profile / "DevToolsActivePort"
        for _ in range(100):
            if marker.exists() and len(marker.read_text().split()) == 2:
                break
            time.sleep(0.1)
        else:
            raise RuntimeError("our Chrome published no DevTools endpoint")
        port, path = marker.read_text().split()
        self.socket = websocket.create_connection(f"ws://127.0.0.1:{port}{path}", timeout=30, origin="http://127.0.0.1")
        pids = [p["id"] for p in self.call("SystemInfo.getProcessInfo")["processInfo"] if p["type"] == "browser"]
        if pids != [self.process.pid]:
            raise RuntimeError(f"DevTools endpoint belongs to pid {pids}, not the browser we started ({self.process.pid})")
        if not self.intercept:
            return
        self.call("Fetch.enable", {"patterns": [{"urlPattern": "*"}]})
        self.call("Target.setAutoAttach", {"autoAttach": True, "waitForDebuggerOnStart": True, "flatten": True})

    # -- protocol -------------------------------------------------------------
    def send(self, method, params=None, session=None) -> int:
        self.mid += 1
        message = {"id": self.mid, "method": method, "params": params or {}}
        if session:
            message["sessionId"] = session
        self.socket.send(json.dumps(message))
        return self.mid

    def call(self, method, params=None, session=None):
        wanted = self.send(method, params, session)
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            if wanted in self.replies:
                reply = self.replies.pop(wanted)
                if "error" in reply:
                    raise RuntimeError(f"{method}: {reply['error']}")
                return reply.get("result", {})
            self._read(1.0)
        raise RuntimeError(f"{method}: timed out")

    def pump(self, seconds: float) -> None:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self._read(0.05)

    def _read(self, timeout: float) -> None:
        self.socket.settimeout(timeout)
        try:
            message = json.loads(self.socket.recv())
        except websocket.WebSocketTimeoutException:
            return
        if "id" in message:
            self.replies[message["id"]] = message
            return
        method, params, session = message["method"], message.get("params", {}), message.get("sessionId")
        if method == "Fetch.requestPaused":
            self._decide(params, session)
        elif method == "Target.attachedToTarget":
            self._attach(params)
        elif method == "Runtime.bindingCalled" and params["name"] == "fcrAdSlot":
            self.abort(f"an ad slot appeared on {params['payload'][:120]}")

    def _attach(self, params) -> None:
        """A new target is held until the interception commands are queued ahead of its resume."""
        session, kind = params["sessionId"], params["targetInfo"]["type"]
        self.targets[session] = kind
        if not self.intercept:
            return
        self.send("Target.setAutoAttach", {"autoAttach": True, "waitForDebuggerOnStart": True, "flatten": True}, session)
        self.send("Fetch.enable", {"patterns": [{"urlPattern": "*"}]}, session)
        if kind in ("page", "iframe"):
            self.send("Runtime.enable", None, session)
            self.send("Runtime.addBinding", {"name": "fcrAdSlot"}, session)
            self.send("Page.enable", None, session)
            for source in self.scripts:
                self.send("Page.addScriptToEvaluateOnNewDocument", {"source": source, "runImmediately": True}, session)
            self.send("Network.enable", None, session)
            self.send("Network.setBypassServiceWorker", {"bypass": not self.local}, session)
        self.send("Runtime.runIfWaitingForDebugger", None, session)

    def _decide(self, params, session) -> None:
        url, kind = params["request"]["url"], params.get("resourceType", "")
        ok = allowed(url, kind, self.local)
        self.decisions.append({"url": url.split("?")[0][:160], "query": urlsplit(url).query[:40] if self.local else "",
                               "type": kind, "target": self.targets.get(session, "browser"), "allowed": ok})
        if ok:
            self.send("Fetch.continueRequest", {"requestId": params["requestId"]}, session)
        elif is_ad_host(url) and not self.local:
            self.abort(f"advertising request attempted ({kind}): {url.split('?')[0][:160]}")  # killed while still paused
        else:
            self.send("Fetch.failRequest", {"requestId": params["requestId"], "errorReason": "BlockedByClient"}, session)

    def abort(self, reason: str):
        self.process.kill()  # our own PID. Kill first: closing the socket first would release paused requests.
        raise Abort(reason)

    # -- page -----------------------------------------------------------------
    def open(self, url: str) -> str:
        target = self.call("Target.createTarget", {"url": "about:blank"})["targetId"]
        session = self.call("Target.attachToTarget", {"targetId": target, "flatten": True})["sessionId"]
        self.targets[session] = "page"
        self.call("Page.enable", None, session)
        self.call("Runtime.enable", None, session)
        self.call("Runtime.addBinding", {"name": "fcrAdSlot"}, session)
        self.call("Fetch.enable", {"patterns": [{"urlPattern": "*"}]}, session)
        self.call("Target.setAutoAttach", {"autoAttach": True, "waitForDebuggerOnStart": True, "flatten": True}, session)
        for source in self.scripts:
            self.call("Page.addScriptToEvaluateOnNewDocument", {"source": source}, session)
        self.call("Page.navigate", {"url": url}, session)
        return session

    def js(self, session, expression):
        result = self.call("Runtime.evaluate", {"expression": expression, "returnByValue": True, "awaitPromise": True}, session)
        if "exceptionDetails" in result:
            raise RuntimeError(result["exceptionDetails"].get("text", "evaluation failed"))
        return result.get("result", {}).get("value")

    def stop(self) -> None:
        if self.process.poll() is None:
            self.process.kill()  # our own PID only
        try:
            self.process.wait(timeout=10)
        finally:
            if self.socket:
                self.socket.close()
            shutil.rmtree(self.profile, ignore_errors=True)


# Self-test fixtures. Each context asks for one ad URL tagged with its own name.
AD = "https://googleads.g.doubleclick.net/pagead/ads?from="
FIXTURES = {
    "index.html": """<!doctype html><body><script>
fetch('%(ad)spage').catch(function(){});
var f=document.createElement('iframe'); f.src='http://localhost:'+location.port+'/frame.html'; document.body.appendChild(f);
new Worker('worker.js'); new SharedWorker('shared.js'); navigator.serviceWorker.register('sw.js');
</script>""",
    "frame.html": "<!doctype html><script>fetch('%(ad)sframe').catch(function(){})</script>",
    "worker.js": "fetch('%(ad)sworker').catch(function(){})",
    "shared.js": "fetch('%(ad)sshared').catch(function(){})",
    "sw.js": "self.addEventListener('install',function(e){e.waitUntil(fetch('%(ad)sservice').catch(function(){}))})",
}
CONTEXTS = ("page", "frame", "worker", "shared", "service")


def selftest() -> None:
    for url, kind in (("https://googleads.g.doubleclick.net/pagead/ads", "Fetch"), (f"https://{TAG_HOST}/pagead/ads", "Script"),
                      (f"https://{TAG_HOST}/pagead/gen_204", "Ping"), (f"https://{TAG_HOST}/pagead/js/x.gif", "Image"),
                      (f"https://{TAG_HOST}/pagead/js/../ads", "Script"), ("https://www.google-analytics.com/g/collect", "Fetch"),
                      ("https://fincrimeradar.org.evil.example/", "Document"), ("http://fincrimeradar.org/", "Document")):
        assert not allowed(url, kind), url
    for url, kind in ((PAGE, "Document"), (f"https://{TAG_HOST}/pagead/js/adsbygoogle.js", "Script"),
                      (f"https://{TAG_HOST}/pagead/managed/js/adsense/m1/show_ads_impl.js", "Script")):
        assert allowed(url, kind), url

    site = Path(tempfile.mkdtemp(prefix="fcr-experiment-site-"))
    for name, body in FIXTURES.items():
        (site / name).write_text(body.replace("%(ad)s", AD), encoding="utf-8")
    server = QuietServer(("127.0.0.1", 0), lambda *a: QuietHandler(*a, directory=str(site)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    try:
        # 1. Interception, in every context. Sandbox and site isolation are on.
        browser = Browser(OFFLINE_RULES, (WATCH,), local=True)
        try:
            page = browser.open(base + "/index.html")
            browser.pump(8)
            seen = {d["query"].split("=")[-1]: d for d in browser.decisions if "doubleclick" in d["url"]}
            print("contexts intercepted:", {k: v["target"] for k, v in seen.items()})
            print("targets attached:", sorted(set(browser.targets.values())))
            missing = [c for c in CONTEXTS if c not in seen]
            assert not missing, f"no interception for: {missing}"
            assert not any(d["allowed"] for d in seen.values())
            assert "iframe" in browser.targets.values(), "the cross site frame was not a separate target"
            assert browser.js(page, "window.adsbygoogle.pauseAdRequests=0;window.adsbygoogle.pauseAdRequests") == 1
            assert browser.js(page, "window.adsbygoogle={loaded:true};window.adsbygoogle.pauseAdRequests=0;window.adsbygoogle.pauseAdRequests") == 1
            # 2. An ad slot aborts and the process is gone.
            try:
                browser.js(page, "document.body.appendChild(Object.assign(document.createElement('ins'),{className:'adsbygoogle'}))")
                browser.pump(3)
                raise AssertionError("an ad slot did not abort the run")
            except Abort as reason:
                assert browser.process.wait(timeout=10) is not None
                print("slot abort:", str(reason)[:60])
        finally:
            browser.stop()

        # 3. An ad request aborts (the live rule, local=False, with nothing resolvable).
        browser = Browser(OFFLINE_RULES, (), local=False)
        try:
            browser.open(AD + "abort")
            browser.pump(5)
            raise AssertionError("an advertising request did not abort the run")
        except Abort as reason:
            assert browser.process.wait(timeout=10) is not None
            print("request abort:", str(reason)[:90])
        finally:
            browser.stop()

        # 4. The resolver rules alone, interception off.
        browser = Browser(LIVE_RULES, (), intercept=False)
        try:
            target = browser.call("Target.createTarget", {"url": "about:blank"})["targetId"]
            session = browser.call("Target.attachToTarget", {"targetId": target, "flatten": True})["sessionId"]
            for host in ("googleads.g.doubleclick.net", "ad.doubleclick.net", "www.googleadservices.com", "tpc.googlesyndication.com"):
                error = browser.call("Page.navigate", {"url": f"https://{host}/"}, session).get("errorText", "")
                assert "ERR_NAME_NOT_RESOLVED" in error, (host, error)
            print("resolver alone: four ad hosts do not resolve")
        finally:
            browser.stop()
    finally:
        server.shutdown()
        shutil.rmtree(site, ignore_errors=True)
    print("self-test passed; no Google ad tag was loaded")


def run(out: str, authorised_by: str) -> None:
    results = {"run": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "authorisedBy": authorised_by, "clicks": 0}
    browser = Browser(LIVE_RULES, (WATCH, INJECT))
    try:
        page = browser.open(PAGE + "?fc=alwaysshow&fctype=gdpr")
        browser.pump(15)
        results["state"] = browser.js(page, STATE)
        results["state"]["pauseHeld"] = results["state"]["paused"] == 1 and not results["state"]["pinFailed"]
        shot = browser.call("Page.captureScreenshot", {"format": "png"}, page)["data"]
        Path(out).with_suffix(".png").write_bytes(base64.b64decode(shot))
    except Abort as reason:
        results["aborted"] = str(reason)
    finally:
        browser.stop()
        results["requests"] = browser.decisions
        results["targets"] = sorted(set(browser.targets.values()))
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
