#!/usr/bin/env python3
"""Headless Chrome regression checks for the analytics consent architecture.

Covers js/consent.js (decision, Basic Consent Mode loader, withdrawal), the banner and
footer control in js/site-chrome.js, and the pages that carry them. Pages are served
from a local server. Every request to another host is intercepted through the CDP Fetch
domain: it is recorded, and answered with a stub, so nothing leaves the machine and the
network evidence is exact.

The scenarios run twice. "as shipped": advertising consent disabled, no Google consent tool.
"activation": the same files served with ADS_CONSENT_ENABLED set to true and the Funding Choices
tag restored in the HTML, answered by one mock per scenario (clear, absent, silent, delayed, stub
only, visible then clear), so the CMP logic is exercised the way activation would run it.

Set CONSENT_EVIDENCE_DIR to write the per scenario network logs and 1280px and 390px
screenshots. CONSENT_CHROME_PATH and CONSENT_DEBUG_PORT override Chrome and the port.
"""

from __future__ import annotations

import base64
import json
import mimetypes
import os
import re
import subprocess
import tempfile
import threading
import time
from collections import deque
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

import requests
import websocket

ROOT = Path(os.environ.get("CONSENT_SITE_ROOT") or Path(__file__).resolve().parents[1])
CHROME_CANDIDATES = (
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
)
KEY = "fcr_consent_record"
LEGACY = "fcr_cookie_consent_v2"
FALLBACK = "fcr_consent_fallback"
GA_ID = "G-FC1VMTE7JH"
ANALYTICS = re.compile(r"googletagmanager\.com|google-analytics\.com|analytics\.google\.com|/g/collect|/j/collect")
EVIDENCE = os.environ.get("CONSENT_EVIDENCE_DIR")
PARTIAL_PAGE = "aml-guide-part1.html"  # footer and banner come from the partial and site-chrome.js
SIX_INLINE = ["index", "about", "knowledge", "sanctions-compliance-guide", "screen", "tm-guide"]

# What a stubbed Funding Choices script defines. 'absent' is a failed request, not a script.
CMP = {
    "clear": "window.__tcfapi=function(c,v,cb){if(c==='ping')cb({gdprApplies:true,cmpLoaded:true,cmpStatus:'loaded',displayStatus:'hidden'});};",
    "silent": "window.__tcfapi=function(){};",
    "delayed": "window.__tcfapi=function(c,v,cb){if(c==='ping')setTimeout(function(){cb({cmpLoaded:true,cmpStatus:'loaded',displayStatus:'hidden'});},4000);};",
    "stub": "window.__tcfapi=function(c,v,cb){if(c==='ping')cb({cmpLoaded:false,cmpStatus:'stub',displayStatus:'hidden'});};",
    "visible": ("window.__fcUntil=Date.now()+2500;Object.defineProperty(window,'__cmpVisible',{get:function(){return Date.now()<window.__fcUntil;}});window.__tcfapi=function(c,v,cb){if(c==='ping')cb({cmpLoaded:true,cmpStatus:'loaded',"
                "displayStatus:Date.now()<window.__fcUntil?'visible':'hidden'});};"),
    # appears 3.5s after navigation (after our banner has shown), then shows its own interface for 3s
    "late": ("Object.defineProperty(window,'__cmpVisible',{get:function(){return Date.now()>window.__fcFrom&&Date.now()<window.__fcTo;}});"
             "window.__fcFrom=Date.now()+3500;window.__fcTo=Date.now()+6500;setTimeout(function(){window.__tcfapi=function(c,v,cb){if(c==='ping')cb({cmpLoaded:true,cmpStatus:'loaded',"
             "displayStatus:window.__cmpVisible?'visible':'hidden'});};},3500);"),
    "throws": "window.__tcfapi=function(){throw new Error('cmp broken');};",
}
GTAG_STUB = ("window.__gtagLoads=(window.__gtagLoads||0)+1;"
             "document.cookie='_ga=GA1.1.1.2; path=/';document.cookie='_ga_FC1VMTE7JH=GS1.1.3; path=/';"
             "document.cookie='_gid=GA1.1.5.6; path=/';document.cookie='_gcl_au=1.1.7; path=/';")
NO_STORAGE = ("Object.defineProperty(window,'localStorage',{get:function(){throw new DOMException('denied','SecurityError');}});")
WATCH = ("window.__overlap=0;setInterval(function(){var b=document.getElementById('cookieBanner');if(b&&!b.hidden&&window.__cmpVisible)window.__overlap++;},50);"
         "window.__bannerSeen=[];new MutationObserver(function(){var b=document.getElementById('cookieBanner');"
         "if(b&&!b.hidden)window.__bannerSeen.push(Date.now());}).observe(document,{subtree:true,childList:true,attributes:true});")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


class QuietServer(ThreadingHTTPServer):
    def handle_error(self, request: object, client_address: object) -> None:
        return


FC_TAG = b'<script async src="https://fundingchoicesmessages.google.com/i/pub-1158691611711023?ers=1"></script>'
ADS_OFF, ADS_ON = b"var ADS_CONSENT_ENABLED = false;", b"var ADS_CONSENT_ENABLED = true;"
SITE_HOST = "fincrimeradar.org"  # served from local files by interception; never contacted


def site_file(path: str, ads: bool = False) -> bytes | None:
    """The bytes served for a site path; with ads=True, as an advertising activation build."""
    file = (ROOT / (path.lstrip("/") or "index.html")).resolve()
    if ROOT.resolve() not in file.parents or not file.is_file():
        return None
    body = file.read_bytes()
    if ads and file.name == "site-chrome.js":
        assert body.count(ADS_OFF) == 1, "site-chrome.js no longer declares the advertising consent switch"
        body = body.replace(ADS_OFF, ADS_ON)
    elif ads and file.suffix == ".html" and b"</head>" in body:
        body = body.replace(b"</head>", FC_TAG + b"</head>", 1)
    return body


FAILURES: list[str] = []
PASSES: list[str] = []


def require(condition: bool, message: str) -> None:
    (PASSES if condition else FAILURES).append(message)
    if not condition:
        print(f"FAIL: {message}")


class Tab:
    """One browser tab over CDP, with request interception and event collection."""

    def __init__(self, ws_url: str, cmp: str, extra_scripts: list[str], ads: bool = False) -> None:
        self.ads = ads
        self.socket = websocket.create_connection(ws_url, timeout=30)
        self.socket.settimeout(0.05)
        self.mid = 0
        self.cmp = cmp
        self.requests: list[dict[str, Any]] = []
        self.hang: list[str] = []      # url fragments whose requests are held open, like a stalled network
        self.fail: list[str] = []      # url fragments answered with a 500
        self.held: list[str] = []
        self.exceptions: list[str] = []
        self.console_errors: list[str] = []
        self.t0 = time.monotonic()
        self.call("Page.enable")
        self.call("Runtime.enable")
        self.call("Network.enable")
        self.call("Emulation.setFocusEmulationEnabled", {"enabled": True})
        self.call("Fetch.enable", {"patterns": [{"urlPattern": "http*", "requestStage": "Request"}]})
        for source in extra_scripts:
            self.call("Page.addScriptToEvaluateOnNewDocument", {"source": source})

    # -- plumbing -------------------------------------------------------------
    def _handle(self, message: dict[str, Any]) -> None:
        method = message.get("method")
        params = message.get("params", {})
        if method == "Fetch.requestPaused":
            self._intercept(params)
        elif method == "Runtime.exceptionThrown":
            details = params.get("exceptionDetails", {})
            self.exceptions.append(details.get("exception", {}).get("description") or details.get("text", "exception"))
        elif method == "Runtime.consoleAPICalled" and params.get("type") == "error":
            self.console_errors.append(" ".join(str(a.get("value", a.get("description", ""))) for a in params.get("args", [])))

    def _send(self, method: str, params: dict[str, Any] | None = None) -> int:
        self.mid += 1
        self.socket.settimeout(30)
        self.socket.send(json.dumps({"id": self.mid, "method": method, "params": params or {}}))
        self.socket.settimeout(0.05)
        return self.mid

    def _intercept(self, params: dict[str, Any]) -> None:
        url = params["request"]["url"]
        rid = params["requestId"]
        host = re.sub(r"^https?://([^/:]+).*$", r"\1", url)
        local = host in ("127.0.0.1", "localhost", SITE_HOST)
        self.requests.append({"t": round(time.monotonic() - self.t0, 3), "url": url, "local": local,
                              "analytics": bool(ANALYTICS.search(url))})
        if local and any(f in url for f in self.hang):
            self.held.append(rid)
            return
        if local and any(f in url for f in self.fail):
            self._send("Fetch.fulfillRequest", {"requestId": rid, "responseCode": 500, "body": ""})
            return
        if local:
            path = urlsplit(url).path
            body = site_file(path, self.ads) if self.ads or host == SITE_HOST else None
            if body is not None:
                self._fulfil(rid, body, mimetypes.guess_type(path)[0] or "text/html")
            elif host == SITE_HOST:
                self._send("Fetch.fulfillRequest", {"requestId": rid, "responseCode": 404, "body": ""})
            else:
                self._send("Fetch.continueRequest", {"requestId": rid})
            return
        if "fundingchoicesmessages.google.com" in url:
            if self.cmp == "absent":
                self._send("Fetch.failRequest", {"requestId": rid, "errorReason": "BlockedByClient"})
                return
            body, ctype = CMP[self.cmp], "application/javascript"
        elif "googletagmanager.com/gtag/js" in url:
            body, ctype = GTAG_STUB, "application/javascript"
        elif url.endswith(".css") or "fonts.googleapis.com" in url:
            body, ctype = "", "text/css"
        else:
            body, ctype = "", "text/plain"
        self._fulfil(rid, body.encode(), ctype)

    def _fulfil(self, rid: str, body: bytes, ctype: str) -> None:
        self._send("Fetch.fulfillRequest", {"requestId": rid, "responseCode": 200,
                   "responseHeaders": [{"name": "Content-Type", "value": ctype}, {"name": "Access-Control-Allow-Origin", "value": "*"}],
                   "body": base64.b64encode(body).decode()})

    def release(self) -> None:
        for rid in self.held:
            self._send("Fetch.continueRequest", {"requestId": rid})
        self.held = []
        self.hang = []

    def pump(self, seconds: float) -> None:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            try:
                self._handle(json.loads(self.socket.recv()))
            except websocket.WebSocketTimeoutException:
                pass

    def call(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        wanted = self._send(method, params)
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            try:
                message = json.loads(self.socket.recv())
            except websocket.WebSocketTimeoutException:
                continue
            if message.get("id") == wanted:
                if "error" in message:
                    raise RuntimeError(f"{method}: {message['error']}")
                return message.get("result", {})
            self._handle(message)
        raise RuntimeError(f"{method}: timed out")

    def js(self, expression: str) -> Any:
        result = self.call("Runtime.evaluate", {"expression": expression, "returnByValue": True, "awaitPromise": True})
        if "exceptionDetails" in result:
            raise RuntimeError(result["exceptionDetails"].get("text", "evaluation failed"))
        return result.get("result", {}).get("value")

    # -- helpers --------------------------------------------------------------
    def viewport(self, width: int, height: int = 800) -> None:
        self.call("Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": 1,
                                                          "mobile": width < 600})

    def goto(self, url: str, settle: float = 0.4) -> float:
        started = time.monotonic()
        self.call("Page.navigate", {"url": url})
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            self.pump(0.1)
            if self.js("document.readyState") == "complete" and self.js("!!window.fcrConsent || !document.querySelector('script[src*=\"consent.js\"]')"):
                break
        self.pump(settle)
        return started

    def banner_visible(self) -> bool:
        return bool(self.js("(()=>{const b=document.getElementById('cookieBanner');return !!b&&!b.hidden&&getComputedStyle(b).display!=='none'&&b.getBoundingClientRect().height>0})()"))

    def wait_banner(self, timeout: float) -> float | None:
        started = time.monotonic()
        while time.monotonic() - started < timeout:
            self.pump(0.1)
            if self.banner_visible():
                return time.monotonic() - started
        return None

    def analytics_requests(self) -> list[dict[str, Any]]:
        return [r for r in self.requests if r["analytics"]]

    def click(self, selector: str) -> None:
        self.js(f"document.querySelector({json.dumps(selector)}).click()")
        self.pump(0.4)

    def stored(self) -> Any:
        """The decision in the stored consent record, or the raw text when it is not a record."""
        return self.js(f"(()=>{{try{{const r=localStorage.getItem('{KEY}');if(r===null)return null;try{{const o=JSON.parse(r);return o&&o.d||r}}catch(e){{return r}}}}catch(e){{return 'THROWS'}}}})()")

    def cookies(self) -> list[str]:
        return [c.split("=")[0].strip() for c in (self.js("document.cookie") or "").split(";") if c.strip()]

    def shot(self, name: str) -> None:
        if not EVIDENCE:
            return
        data = self.call("Page.captureScreenshot", {"format": "png"})["data"]
        Path(EVIDENCE, "screenshots").mkdir(parents=True, exist_ok=True)
        Path(EVIDENCE, "screenshots", name).write_bytes(base64.b64decode(data))

    def save_log(self, name: str) -> None:
        if not EVIDENCE:
            return
        Path(EVIDENCE, "network").mkdir(parents=True, exist_ok=True)
        external = [r for r in self.requests if not r["local"]]
        Path(EVIDENCE, "network", f"{name}.json").write_text(json.dumps(external, indent=1), encoding="utf-8")


class Harness:
    def __init__(self, flags: tuple[str, ...] = ()) -> None:
        self.ads = False  # True: tabs are served the activation build, where the CMP mocks take effect
        configured = os.environ.get("CONSENT_CHROME_PATH")
        chrome = Path(configured) if configured else next((p for p in CHROME_CANDIDATES if p.exists()), None)
        if not chrome or not chrome.exists():
            raise RuntimeError("Chrome not found (set CONSENT_CHROME_PATH)")
        self.server = QuietServer(("127.0.0.1", 0), lambda *a: QuietHandler(*a, directory=str(ROOT)))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self.server.server_address[1]}"
        self.port = int(os.environ.get("CONSENT_DEBUG_PORT", "9457"))
        self.profile = Path(tempfile.mkdtemp(prefix="fcr-consent-chrome-"))
        self.process = subprocess.Popen([
            str(chrome), "--headless=new", "--disable-gpu", "--no-sandbox", "--disable-background-networking",
            f"--remote-debugging-port={self.port}", "--remote-allow-origins=*", f"--user-data-dir={self.profile}", *flags, "about:blank",
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(80):
            try:
                requests.get(f"http://127.0.0.1:{self.port}/json/version", timeout=0.5).raise_for_status()
                break
            except requests.RequestException:
                time.sleep(0.15)
        else:
            raise RuntimeError("headless Chrome did not start")

    def tab(self, cmp: str = "clear", width: int = 1280, stored: str | None = None, no_storage: bool = False, pre: str = "", fresh: bool = True, offset_days: int = 0) -> Tab:
        info = requests.put(f"http://127.0.0.1:{self.port}/json/new?about:blank", timeout=5).json()
        scripts = [WATCH]
        if no_storage:
            scripts.append(NO_STORAGE)
        elif stored is not None:
            # Seeds the stored value once per tab before any page script, to model a returning visitor.
            scripts.append(f"try{{if(!sessionStorage.getItem('__seeded')){{{seed(stored)}sessionStorage.setItem('__seeded','1');}}}}catch(e){{}}")
        if offset_days:
            scripts.append(f"(function(){{var n=Date.now;Date.now=function(){{return n.call(Date)+{offset_days}*86400000;}};}})();")
        if pre:
            scripts.append(pre)  # after the seed, so a hostile storage stub cannot block the seeding itself
        tab = Tab(info["webSocketDebuggerUrl"], cmp, scripts, ads=self.ads)
        tab.target_id = info["id"]
        tab.viewport(width)
        if fresh:
            tab.call("Network.clearBrowserCookies")
        if not no_storage and fresh:
            tab.goto(self.base + "/privacy.html", settle=0.1)
            tab.js("try{localStorage.clear();sessionStorage.clear();}catch(e){}")  # clear() is not overridden by the ignore-writes stubs, removeItem is
            tab.requests.clear()
        return tab

    def close(self, tab: Tab) -> None:
        try:
            requests.get(f"http://127.0.0.1:{self.port}/json/close/{tab.target_id}", timeout=3)
        except requests.RequestException:
            pass

    def stop(self) -> None:
        self.process.terminate()
        try:
            self.process.wait(timeout=8)
        except subprocess.TimeoutExpired:
            self.process.kill()  # this harness started the process, so this is its own PID


def seed(stored: str) -> str:
    """JS that writes the stored state a returning visitor would have.
    'accepted'/'rejected': a valid record a minute old. 'age:<decision>:<days>': a record that old.
    'raw:<text>': that text verbatim under the record key. 'legacy:<text>': the pre-versioned key only."""
    if stored.startswith("raw:"):
        return f"localStorage.setItem('{KEY}',{json.dumps(stored[4:])});"
    if stored.startswith("legacy:"):
        return f"localStorage.setItem('{LEGACY}',{json.dumps(stored[7:])});"
    if stored.startswith("age:"):
        _, decision, days = stored.split(":")
        return f"localStorage.setItem('{KEY}',JSON.stringify({{v:1,d:'{decision}',at:Date.now()-{days}*86400000}}));"
    return f"localStorage.setItem('{KEY}',JSON.stringify({{v:1,d:'{stored}',at:Date.now()-60000}}));"


def run() -> None:
    h = Harness()
    try:
        for ads, label in ((False, "as shipped"), (True, "activation")):
            h.ads = ads
            before = len(PASSES), len(FAILURES)
            scenarios(h)
            print(f"{label}: {len(PASSES) - before[0]} passed, {len(FAILURES) - before[1]} failed")
    finally:
        h.stop()
    print(f"\n{len(PASSES)} checks passed, {len(FAILURES)} failed")
    if FAILURES:
        raise SystemExit(1)


def scenarios(h: Harness) -> None:
    url = h.base + "/" + PARTIAL_PAGE

    # 1. First visit, no stored decision, CMP clear -------------------------------------------
    t = h.tab("clear")
    shown = None
    t.goto(url, settle=0)
    shown = t.wait_banner(4)
    require(shown is not None, "first visit: banner appears with no stored decision")
    require(t.js("document.querySelectorAll('#cookieBanner').length") == 1, "first visit: exactly one banner element")
    require(t.js("document.querySelectorAll('#fcr-consent-style').length") == 1, "first visit: one consent stylesheet")
    t.pump(5)
    require(t.banner_visible(), "first visit: banner is not auto dismissed after 5 seconds")
    require(t.stored() is None, "first visit: nothing is stored without a click")
    require(t.analytics_requests() == [], "first visit: no analytics request before acceptance")
    require(not any("gtag/js" in r["url"] for r in t.requests), "first visit: gtag.js is never requested before acceptance")
    require(t.js("!window.__gtagLoads") and t.cookies() == [] or not any(c.startswith("_ga") for c in t.cookies()), "first visit: no analytics cookie before acceptance")
    require(t.js("window.dataLayer.filter(e=>e[0]==='config'||e[0]==='js'||e[0]==='event').length") == 0, "first visit: no config, js or event pushed to dataLayer")
    reject_style = t.js("(()=>{const s=n=>{const e=document.querySelector('[data-fcr-consent=\"'+n+'\"]');const c=getComputedStyle(e),r=e.getBoundingClientRect();return {bg:c.backgroundColor,color:c.color,fs:c.fontSize,fw:c.fontWeight,border:c.borderTopWidth+c.borderTopColor,h:Math.round(r.height),w:Math.round(r.width),ff:c.fontFamily}};return [s('reject'),s('accept')]})()")
    require(reject_style[0] == reject_style[1], f"equal prominence: accept and reject share every computed style and size ({reject_style})")
    require(reject_style[0]["h"] >= 44, f"tap target: buttons at least 44px tall ({reject_style[0]['h']})")
    fc = [r for r in t.requests if "fundingchoices" in r["url"]]
    if h.ads:
        require(bool(fc) and t.js("typeof window.__tcfapi") == "function", "activation: the mock consent tool is requested and installed")
    else:
        require(not fc and t.js("typeof window.__tcfapi") == "undefined", "as shipped: no consent tool is requested or present")
        wait = t.js("window.__bannerSeen[0]-performance.timing.domContentLoadedEventEnd")
        require(wait is not None and wait < 250, f"as shipped: banner is shown at DOM ready, not after a CMP wait ({wait}ms)")
    t.shot("first-visit-1280.png")
    t.save_log("01-first-visit-cmp-clear")
    h.close(t)

    if h.ads:
        # 2. CMP unavailable, blocked, silent, delayed, stub only, throwing -----------------------
        for cmp, limit in (("absent", 4.5), ("silent", 4.5), ("delayed", 4.5), ("stub", 4.5), ("throws", 2.5)):
            t = h.tab(cmp)
            t.goto(url, settle=0)
            shown = t.wait_banner(limit + 1)
            require(shown is not None and shown <= limit, f"CMP {cmp}: banner appears within {limit}s ({shown})")
            require(t.js("document.querySelectorAll('#cookieBanner').length") == 1, f"CMP {cmp}: exactly one banner")
            require(t.analytics_requests() == [], f"CMP {cmp}: no analytics request")
            t.save_log(f"02-cmp-{cmp}")
            h.close(t)

        # A CMP that exists from the first instruction but never answers (the case that used to hide the banner for good)
        t = h.tab("absent", pre=CMP["silent"])  # the Funding Choices script itself is blocked, so only this stub exists
        t.goto(url, settle=0)
        shown = t.wait_banner(5.5)
        require(shown is not None and shown <= 4.5, f"CMP present but silent from the start: banner appears within 4.5s ({shown})")
        t.pump(2)
        require(t.analytics_requests() == [], "CMP present but silent from the start: no analytics request")
        h.close(t)
        t = h.tab("absent", pre=CMP["throws"])
        t.goto(url, settle=0)
        require(t.wait_banner(3) is not None and t.exceptions == [], "CMP present but throwing from the start: banner appears, no uncaught exception")
        h.close(t)

        # 3. CMP shows its own interface first: no overlap, then ours ------------------------------
        t = h.tab("visible")
        t.goto(url, settle=0)
        t.pump(1.2)
        require(not t.banner_visible(), "CMP visible: analytics banner waits while Google's interface is displayed")
        shown = t.wait_banner(6)
        require(shown is not None, "CMP visible: analytics banner appears after the CMP interface clears")
        t.save_log("03-cmp-visible-then-clear")
        h.close(t)

    # 4. Acceptance -----------------------------------------------------------------------------
    t = h.tab("clear")
    t.goto(url)
    t.wait_banner(4)
    before = len(t.requests)
    t.click('[data-fcr-consent="accept"]')
    t.pump(1)
    require(t.stored() == "accepted", "accept: 'accepted' stored")
    require(not t.banner_visible(), "accept: banner closes")
    gtag = [r for r in t.requests[before:] if "gtag/js" in r["url"]]
    require(len(gtag) == 1 and f"id={GA_ID}" in gtag[0]["url"], "accept: gtag.js requested exactly once, only after the click")
    require(not any(r["analytics"] for r in t.requests[:before]), "accept: no analytics request before the click")
    require(t.js("window.dataLayer.some(e=>e[0]==='consent'&&e[1]==='update'&&e[2].analytics_storage==='granted')"), "accept: analytics_storage granted")
    require(not t.js("window.dataLayer.some(e=>e[0]==='consent'&&e[2]&&(e[2].ad_storage==='granted'||e[2].ad_user_data==='granted'))"), "accept: advertising signals never granted by this code")
    t.save_log("04-accept")
    # returning visitor: analytics resumes, no banner flash, no duplicate
    t.requests.clear()
    t.goto(h.base + "/about.html")
    t.pump(1.5)
    require(t.js("window.__bannerSeen.length") == 0 and not t.banner_visible(), "returning accepted visitor: banner never appears")
    require(t.js("document.querySelectorAll('#cookieBanner').length") == 0, "returning visitor: no banner element is even created")
    require(any("gtag/js" in r["url"] for r in t.requests), "returning accepted visitor: analytics loads")
    h.close(t)

    # 5. Rejection ---------------------------------------------------------------------------
    t = h.tab("clear")
    t.goto(url)
    t.wait_banner(4)
    t.click('[data-fcr-consent="reject"]')
    require(t.stored() == "rejected", "reject: 'rejected' stored")
    require(not t.banner_visible(), "reject: banner closes")
    t.goto(h.base + "/index.html")
    t.pump(2)
    t.goto(url)
    t.pump(2)
    require(t.analytics_requests() == [], "reject: no analytics request on this or later pages")
    require(t.js("window.__bannerSeen.length") == 0, "reject: banner does not return")
    t.save_log("05-reject-and-navigate")
    h.close(t)

    # 6. Invalid stored values are not decisions ---------------------------------------------------
    for bad in ("true", "1", "ACCEPTED", "granted", "", "{\"v\":\"accepted\"}", "accepted "):
        t = h.tab("clear", stored=f"raw:{bad}")
        t.goto(url, settle=0)
        shown = t.wait_banner(4)
        require(shown is not None, f"invalid stored value {bad!r}: banner is shown")
        require(t.analytics_requests() == [], f"invalid stored value {bad!r}: no analytics request")
        h.close(t)

    # 7. Storage unavailable -------------------------------------------------------------------------
    t = h.tab("clear", no_storage=True)
    t.goto(url, settle=0)
    shown = t.wait_banner(4)
    require(shown is not None, "storage blocked: banner is shown")
    require(t.exceptions == [], f"storage blocked: no uncaught exception on load ({t.exceptions})")
    t.click('[data-fcr-consent="accept"]')
    t.pump(1)
    require(t.exceptions == [], f"storage blocked: no uncaught exception on accept ({t.exceptions})")
    require(any("gtag/js" in r["url"] for r in t.requests), "storage blocked: accept still applies for this page view")
    require("page view only" in (t.js("document.querySelector('.fcr-consent-live').textContent") or ""), "localStorage blocked: an acceptance has one home, so the visitor is told it applies to this page view only")
    require(FALLBACK not in t.cookies(), "localStorage blocked: an acceptance is never copied to a cookie")
    mark = len(t.requests)
    t.goto(h.base + "/index.html", settle=0)
    require(t.wait_banner(4) is not None and not any(r["analytics"] for r in t.requests[mark:]), "localStorage blocked: the next page asks again and sends nothing")
    t.save_log("07-storage-blocked-accept")
    h.close(t)
    ALL_BLOCKED = ("Object.defineProperty(document,'cookie',{configurable:true,get(){throw new DOMException('b','SecurityError')},set(){throw new DOMException('b','SecurityError')}});"
                   "Object.defineProperty(window,'sessionStorage',{configurable:true,get(){throw new DOMException('b','SecurityError')}});")
    t = h.tab("clear", no_storage=True, pre=ALL_BLOCKED)
    t.goto(url, settle=0)
    t.wait_banner(4)
    t.click('[data-fcr-consent="accept"]')
    t.pump(1)
    require("page view only" in (t.js("document.querySelector('.fcr-consent-live').textContent") or ""), "every channel blocked: visitor is told the choice is not remembered")
    require(not any("consent.js" in e or "site-chrome.js" in e for e in t.exceptions), f"every channel blocked: no uncaught exception from consent code ({t.exceptions})")
    h.close(t)
    t = h.tab("clear", no_storage=True)
    t.goto(url, settle=0)
    t.wait_banner(4)
    t.click('[data-fcr-consent="reject"]')
    require(t.exceptions == [] and t.analytics_requests() == [], "storage blocked: reject raises nothing and sends nothing")
    h.close(t)

    # 8. Withdrawal and later navigation --------------------------------------------------------------
    t = h.tab("clear", stored="accepted")
    t.goto(url)
    t.pump(1)
    require(any(c.startswith("_ga") for c in t.cookies()), "withdrawal setup: analytics cookies exist after acceptance")
    require(t.js("document.querySelectorAll('[data-fcr-consent-open]').length") == 1 and
            t.js("!document.querySelector('[data-fcr-consent-open]').hidden"), "footer: one visible analytics preferences control")
    require(t.js("!document.querySelector('[data-fcr-ad-prefs]') && !/showRevocationMessage|Privacy and cookie settings/.test(document.querySelector('footer').innerHTML)"),
            "footer: no advertising privacy link")
    t.js("document.querySelector('[data-fcr-consent-open]').click()")
    t.pump(0.4)
    require(t.banner_visible() and "currently on" in t.js("document.getElementById('fcrConsentState').textContent"), "preferences: opens showing the current state")
    require(t.js("document.querySelectorAll('#cookieBanner').length") == 1, "preferences: still a single banner")
    t.shot("preferences-1280.png")
    t.click('[data-fcr-consent="reject"]')
    require(t.stored() == "rejected", "withdrawal: rejected stored")
    require(not any(c.startswith("_ga") or c == "_gid" for c in t.cookies()), f"withdrawal: analytics cookies removed ({t.cookies()})")
    require("_gcl_au" in t.cookies(), "withdrawal: advertising cookie is left alone")
    require(t.js(f"window['ga-disable-{GA_ID}']===true"), "withdrawal: GA disable switch set")
    mark = len(t.requests)
    length = t.js("window.dataLayer.length")
    t.js("window.gtag('event','after_withdrawal')")
    t.pump(1.5)
    require(t.js("window.dataLayer.length") == length, "withdrawal: later gtag events are dropped")
    require(not any(r["analytics"] for r in t.requests[mark:]), "withdrawal: no analytics request after withdrawal")
    t.goto(h.base + "/index.html")
    t.pump(2)
    require(not any(r["analytics"] for r in t.requests[mark:]), "withdrawal: no analytics request on the next page")
    require(t.js("window.__bannerSeen.length") == 0, "withdrawal: banner does not return on the next page")
    # and consent can be given again
    t.js("document.querySelector('[data-fcr-consent-open]').click()")
    t.pump(0.4)
    t.click('[data-fcr-consent="accept"]')
    t.pump(1)
    require(t.stored() == "accepted" and any("gtag/js" in r["url"] for r in t.requests[mark:]), "withdrawal: re-acceptance restores analytics")
    t.save_log("08-withdrawal-and-navigation")
    h.close(t)

    # 9. Close without choosing keeps the previous state; Escape works ----------------------------------
    t = h.tab("clear", stored="rejected")
    t.goto(url)
    t.js("document.querySelector('[data-fcr-consent-open]').click()")
    t.pump(0.3)
    t.js("document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}))")
    t.pump(0.2)
    require(not t.banner_visible() and t.stored() == "rejected", "preferences: Escape closes without changing the choice")
    require(t.analytics_requests() == [], "preferences: closing sends nothing")
    h.close(t)

    # 10. Viewports ----------------------------------------------------------------------------------
    for width in (1280, 390):
        t = h.tab("clear", width=width)
        t.goto(url, settle=0)
        t.wait_banner(4)
        geo = t.js("(()=>{const b=document.getElementById('cookieBanner').getBoundingClientRect();const bs=[...document.querySelectorAll('.fcr-consent-btn')].map(e=>{const r=e.getBoundingClientRect();return {w:Math.round(r.width),h:Math.round(r.height),l:Math.round(r.left),r:Math.round(r.right),t:Math.round(r.top)}});"
                   "return {vw:innerWidth,vh:innerHeight,bt:b.top,bb:b.bottom,bl:b.left,br:b.right,sw:document.documentElement.scrollWidth,bs,pad:document.body.style.paddingBottom}})()")
        require(geo["sw"] <= geo["vw"], f"{width}px: no horizontal overflow ({geo['sw']} vs {geo['vw']})")
        require(geo["bl"] >= 0 and geo["br"] <= geo["vw"] and geo["bb"] <= geo["vh"] + 1, f"{width}px: banner sits inside the viewport")
        require(all(b["h"] >= 44 and b["l"] >= 0 and b["r"] <= geo["vw"] for b in geo["bs"]), f"{width}px: both buttons reachable and at least 44px tall")
        require(geo["bs"][0]["w"] == geo["bs"][1]["w"] and geo["bs"][0]["h"] == geo["bs"][1]["h"], f"{width}px: buttons are the same size")
        require((geo["bb"] - geo["bt"]) <= geo["vh"] * 0.9, f"{width}px: banner leaves at least 10% of the viewport")
        if width == 390:
            require(geo["bs"][0]["l"] == geo["bs"][1]["l"] and geo["bs"][0]["t"] != geo["bs"][1]["t"], "390px: buttons stack full width")
        a11y = t.js("(()=>{const b=document.getElementById('cookieBanner');return {role:b.getAttribute('role'),label:b.getAttribute('aria-labelledby'),btn:[...b.querySelectorAll('button')].every(e=>e.tagName==='BUTTON'&&e.type==='button')}})()")
        require(a11y == {"role": "dialog", "label": "fcrConsentTitle", "btn": True}, f"{width}px: dialog role, label and real buttons ({a11y})")
        t.shot(f"first-visit-{width}.png")
        if width == 390:
            t.js("document.getElementById('cookieBanner').querySelector('[data-fcr-consent=\"reject\"]').focus()")
            t.pump(0.2)
            require(t.js("getComputedStyle(document.activeElement).outlineStyle") != "none", "390px: focused button shows a focus outline")
            t.js("window.scrollTo({top:document.body.scrollHeight,behavior:'instant'})")
            t.pump(1.2)
            t.shot("page-bottom-390-with-banner.png")
        h.close(t)

    # 11. Footer control at 390px and every page that carries the banner ------------------------------------
    t = h.tab("clear", width=390, stored="rejected")
    t.goto(url)
    t.js("document.querySelector('[data-fcr-consent-open]').scrollIntoView({block:'center',behavior:'instant'})")
    t.pump(1.2)
    box = t.js("(()=>{const r=document.querySelector('[data-fcr-consent-open]').getBoundingClientRect();return {w:r.width,h:r.height,l:r.left,r:r.right,vw:innerWidth}})()")
    require(box["l"] >= 0 and box["r"] <= box["vw"] and box["h"] > 0, f"390px: footer analytics control is on screen ({box})")
    iso = t.js("(()=>{const g=e=>{const c=getComputedStyle(e);return [c.backgroundColor,c.borderTopWidth,c.fontFamily,c.fontSize,c.color,c.paddingTop,c.textDecorationLine].join('|')};return [g(document.querySelector('[data-fcr-consent-open]')),g(document.querySelector('footer a.footer-link'))]})()")
    require(iso[0] == iso[1], f"component isolation: footer control computes exactly like its sibling links, brand.css button rules do not leak ({iso})")
    t.js("document.querySelector('[data-fcr-consent-open]').dispatchEvent(new MouseEvent('mouseover',{bubbles:true}))")
    require(t.js("getComputedStyle(document.querySelector('[data-fcr-consent-open]')).transform") in ("none", "matrix(1, 0, 0, 1, 0, 0)"), "component isolation: no brand hover transform on the footer control")
    t.shot("footer-390.png")
    t.js("document.querySelector('[data-fcr-consent-open]').click()")
    t.pump(0.4)
    t.shot("preferences-390.png")
    h.close(t)

    for name in SIX_INLINE + ["fincrime-week", "privacy"]:
        t = h.tab("clear")
        t.goto(h.base + f"/{name}.html", settle=0)
        shown = t.wait_banner(4.5 if name not in ("privacy", "fincrime-week") else 0.5)
        if name in ("privacy", "fincrime-week"):
            require(shown is None, f"{name}: no first-visit banner on a page without analytics")
            require(t.js("document.querySelectorAll('[data-fcr-consent-open]').length") == 1, f"{name}: preferences control present")
            t.pump(2)
            require(t.analytics_requests() == [], f"{name}: never loads analytics")
        else:
            require(shown is not None, f"{name}: banner appears")
            require(t.js("document.querySelectorAll('#cookieBanner').length") == 1, f"{name}: exactly one banner (no inline duplicate)")
            require(t.js("document.querySelectorAll('[data-fcr-consent-open]').length") == 1, f"{name}: exactly one footer analytics control")
            require(t.js("!document.querySelector('[data-fcr-ad-prefs]')"), f"{name}: no advertising privacy link")
            require(t.analytics_requests() == [], f"{name}: no analytics request on first visit")
        h.close(t)

    # 12. Returning visitors never see a flash, on a slow partial too -------------------------------------
    for decision in ("accepted", "rejected"):
        t = h.tab("clear", stored=decision)
        t.goto(h.base + "/index.html", settle=0)
        t.pump(3.5)
        require(t.js("window.__bannerSeen.length") == 0, f"returning {decision} visitor on index: banner never became visible")
        h.close(t)

    # 13b. Records that are not a valid, current, versioned decision --------------------------------------------
    for label, stored in (("legacy bare accepted value", "legacy:accepted"), ("record of another version", 'raw:{"v":2,"d":"accepted","at":1}'),
                          ("accepted 181 days ago", "age:accepted:181"), ("rejected 181 days ago", "age:rejected:181"),
                          ("dated in the future", "age:accepted:-30")):
        t = h.tab("clear", stored=stored)
        t.goto(url, settle=0)
        require(t.wait_banner(4) is not None, f"{label}: banner is shown")
        require(t.analytics_requests() == [], f"{label}: no analytics request")
        h.close(t)
    t = h.tab("clear", stored="age:accepted:179")
    t.goto(url)
    t.pump(1)
    require(any("gtag/js" in r["url"] for r in t.requests) and not t.banner_visible(), "accepted 179 days ago: still honoured, no banner")
    t.js("document.querySelector('[data-fcr-consent-open]').click()")
    t.pump(0.3)
    t.click('[data-fcr-consent="reject"]')
    rec = t.js(f"JSON.parse(localStorage.getItem('{KEY}'))")
    require(rec["v"] == 1 and rec["d"] == "rejected" and isinstance(rec["at"], int), f"choice is stored as a versioned dated record ({rec})")
    require(t.js(f"localStorage.getItem('{LEGACY}')") is None, "reject removes the legacy mirror")
    h.close(t)

    # 14. Withdrawal fails closed across navigation, even when the storage write fails ---------------------
    IGNORED = "Storage.prototype.setItem=function(){};Storage.prototype.removeItem=function(){};"
    THROWING = ("Storage.prototype.setItem=function(){throw new DOMException('quota','QuotaExceededError')};"
                "Storage.prototype.removeItem=function(){throw new DOMException('quota','QuotaExceededError')};")
    for label, pre in (("silently ignored", IGNORED), ("throwing", THROWING)):
        t = h.tab("clear", stored="accepted", pre=pre)
        t.goto(url)
        t.pump(1)
        require(any("gtag/js" in r["url"] for r in t.requests), f"{label} writes: stored acceptance loads analytics")
        t.js("document.querySelector('[data-fcr-consent-open]').click()")
        t.pump(0.3)
        t.click('[data-fcr-consent="reject"]')
        require(t.stored() == "accepted", f"{label} writes: precondition, the stored value really could not be changed")
        require(t.exceptions == [], f"{label} writes: withdrawal raises nothing ({t.exceptions})")
        require(FALLBACK in t.cookies(), f"{label} writes: fallback withdrawal cookie set")
        mark = len(t.requests)
        for page in ("/index.html", "/about.html", "/" + PARTIAL_PAGE):
            t.goto(h.base + page)
            t.pump(1.5)
            require(t.js(f"window['ga-disable-{GA_ID}']===true"), f"{label} writes: {page} loads with analytics disabled")
        require(not any(r["analytics"] for r in t.requests[mark:]), f"{label} writes: no analytics request on any later page")
        require(not any(c.startswith("_ga") for c in t.cookies()), f"{label} writes: no analytics cookie on later pages")
        require(t.js("window.__bannerSeen.length") == 0, f"{label} writes: withdrawal is a decision, so no banner")
        t.save_log(f"14-withdrawal-{label.split()[0]}-writes")
        h.close(t)

    # 15. Blocked cookie access cannot interrupt withdrawal ---------------------------------------------------
    t = h.tab("clear", stored="accepted")
    t.goto(url)
    t.pump(1)
    t.js("Object.defineProperty(document,'cookie',{configurable:true,get(){throw new DOMException('blocked','SecurityError')},set(){throw new DOMException('blocked','SecurityError')}});0")
    t.js("document.querySelector('[data-fcr-consent-open]').click()")
    t.pump(0.3)
    t.click('[data-fcr-consent="reject"]')
    require(t.exceptions == [], f"blocked cookies: withdrawal raises nothing ({t.exceptions})")
    require(t.stored() == "rejected" and not t.banner_visible(), "blocked cookies: choice stored and banner closed")
    require(t.js(f"window['ga-disable-{GA_ID}']===true"), "blocked cookies: collection stopped")
    length = t.js("window.dataLayer.length")
    t.js("window.gtag('event','after_withdrawal')")
    require(t.js("window.dataLayer.length") == length, "blocked cookies: later events dropped")
    mark = len(t.requests)
    t.goto(h.base + "/index.html")
    t.pump(1.5)
    require(not any(r["analytics"] for r in t.requests[mark:]), "blocked cookies: nothing sent on the next page")
    h.close(t)

    # 16. Another tab: withdrawal, invalidation, acceptance ------------------------------------------------------
    a = h.tab("clear", stored="accepted")
    a.goto(url)
    a.pump(1)
    require(any("gtag/js" in r["url"] for r in a.requests), "cross tab: tab A starts with analytics running")
    b = h.tab("clear", fresh=False)
    b.goto(h.base + "/about.html")
    b.pump(0.8)
    b.js("document.querySelector('[data-fcr-consent-open]').click()")
    b.pump(0.3)
    b.click('[data-fcr-consent="reject"]')
    a.pump(1.2)
    require(a.js(f"window['ga-disable-{GA_ID}']===true"), "cross tab: withdrawal in tab B stops analytics in tab A")
    length = a.js("window.dataLayer.length")
    a.js("window.gtag('event','late_event')")
    require(a.js("window.dataLayer.length") == length, "cross tab: tab A drops later events")
    require(not any(c.startswith("_ga") for c in a.cookies()), "cross tab: analytics cookies removed")
    require(not a.banner_visible(), "cross tab: withdrawal is a decision, so tab A shows no banner")
    h.close(a)
    h.close(b)
    for label, mutate in (("cleared", "localStorage.clear()"), ("corrupted", f"localStorage.setItem('{KEY}','banana')")):
        a = h.tab("clear", stored="accepted")
        a.goto(url)
        a.pump(1)
        b = h.tab("clear", fresh=False)
        b.goto(h.base + "/about.html")
        b.pump(0.5)
        b.js(mutate)
        a.pump(1.5)
        require(a.js(f"window['ga-disable-{GA_ID}']===true"), f"cross tab: storage {label} in another tab stops analytics")
        require(a.banner_visible(), f"cross tab: storage {label} asks the visitor again")
        require(a.js("document.querySelectorAll('#cookieBanner').length") == 1, f"cross tab: storage {label} still one banner")
        h.close(a)
        h.close(b)
    a = h.tab("clear")
    a.goto(url)
    a.wait_banner(4)
    b = h.tab("clear", fresh=False)
    b.goto(h.base + "/about.html")
    b.wait_banner(4)
    b.click('[data-fcr-consent="accept"]')
    a.pump(1.5)
    require(not a.banner_visible() and any("gtag/js" in r["url"] for r in a.requests), "cross tab: acceptance in tab B closes A's banner and starts analytics there")
    a.save_log("16-cross-tab-accept")
    h.close(a)
    h.close(b)

    # 17. History navigation (bfcache restore or reload) after a withdrawal ----------------------------------------------
    t = h.tab("clear", stored="accepted")
    t.goto(url)
    t.pump(1)
    t.goto(h.base + "/about.html")
    t.js("document.querySelector('[data-fcr-consent-open]').click()")
    t.pump(0.3)
    t.click('[data-fcr-consent="reject"]')
    mark = len(t.requests)
    t.js("history.back()")
    t.pump(3)
    require(t.js("location.pathname").endswith(PARTIAL_PAGE), "history: went back to the earlier page")
    require(t.js(f"window['ga-disable-{GA_ID}']===true"), "history: restored page has analytics disabled")
    require(not any(r["analytics"] for r in t.requests[mark:]), "history: no analytics request after going back")
    require(not any(c.startswith("_ga") for c in t.cookies()), "history: no analytics cookie after going back")
    h.close(t)

    # 18. The banner does not wait for the nav and footer requests --------------------------------------------------------
    t = h.tab("clear")
    t.hang = ["/partials/"]
    t.goto(url, settle=0)
    shown = t.wait_banner(4)
    require(shown is not None, f"stalled partials: banner appears without them ({shown})")
    require(t.js("document.querySelectorAll('[data-fcr-consent-open]').length") == 0, "stalled partials: footer control not there yet")
    t.click('[data-fcr-consent="reject"]')
    require(t.stored() == "rejected", "stalled partials: choice works before the partials arrive")
    t.release()
    t.pump(1.5)
    require(t.js("document.querySelectorAll('[data-fcr-consent-open]').length") == 1 and
            t.js("!document.querySelector('[data-fcr-consent-open]').hidden"), "stalled partials: footer control appears and works when the partial arrives")
    require(t.js("document.querySelectorAll('#cookieBanner').length") == 1 and not t.banner_visible(), "stalled partials: still one banner, closed")
    h.close(t)
    t = h.tab("clear")
    t.fail = ["/partials/"]
    t.goto(url, settle=0)
    require(t.wait_banner(4) is not None, "failed partials: banner appears")
    require(t.js("document.querySelectorAll('#cookieBanner').length") == 1 and t.js("document.querySelectorAll('[data-fcr-consent-open]').length") == 1,
            "failed partials: one banner and the fallback footer control")
    h.close(t)

    if h.ads:
        # 19. A CMP that arrives late and opens its own interface: no overlap, our prompt returns --------------------------------
        t = h.tab("absent", pre=CMP["late"])
        t.goto(url, settle=0)
        shown = t.wait_banner(4.5)
        require(shown is not None, "late CMP: our banner appears first, as the CMP had not arrived")
        t.pump(2.4)
        require(not t.banner_visible(), "late CMP: banner steps aside while Google's interface is displayed")
        require(t.stored() is None, "late CMP: stepping aside is not a choice")
        back = t.wait_banner(6)
        require(back is not None, "late CMP: banner returns once Google's interface has cleared and there is still no choice")
        require(t.js("window.__overlap") <= 8, f"late CMP: at most about 400ms overlap between the two interfaces ({t.js('window.__overlap')} samples of 50ms)")
        require(t.js("document.querySelectorAll('#cookieBanner').length") == 1, "late CMP: still one banner")
        require(t.analytics_requests() == [], "late CMP: no analytics request throughout")
        t.save_log("19-late-cmp-overlap")
        h.close(t)
        t = h.tab("visible")
        t.goto(url, settle=0)
        t.wait_banner(6)
        t.pump(1)
        require(t.js("window.__overlap") <= 2, f"CMP visible first: no overlap at all ({t.js('window.__overlap')})")
        h.close(t)

    # 20. Expiry of a withdrawal copy never resurrects an earlier acceptance ---------------------------------------------
    IGN = "Storage.prototype.setItem=function(){};Storage.prototype.removeItem=function(){};"
    t = h.tab("clear", stored="age:accepted:100", pre=IGN)   # accepted 100 days ago; later writes are ignored
    t.goto(url)
    t.pump(1)
    require(any("gtag/js" in r["url"] for r in t.requests), "expiry: the 100 day old acceptance is honoured while valid")
    t.js("document.querySelector('[data-fcr-consent-open]').click()")
    t.pump(0.3)
    t.click('[data-fcr-consent="reject"]')
    require(t.stored() == "accepted" and FALLBACK in t.cookies(), "expiry: precondition, withdrawal exists only as the fallback copy")
    # 181 days later both copies are past their lifetime: the cookie is gone, the old record is expired
    t.call("Network.deleteCookies", {"name": FALLBACK, "url": h.base})
    t.js("(()=>{const f=document.createElement('iframe');document.body.appendChild(f);f.contentWindow.Storage.prototype.removeItem.call(sessionStorage,'" + FALLBACK + "');f.remove();0})()")
    t.call("Page.addScriptToEvaluateOnNewDocument", {"source": "(function(){var n=Date.now;Date.now=function(){return n.call(Date)+181*86400000;};})();"})
    mark = len(t.requests)
    t.goto(h.base + "/index.html", settle=0)
    shown = t.wait_banner(4)
    require(t.js("window.fcrConsent.decision()") is None, "expiry: decision is null, not the earlier acceptance")
    require(shown is not None, "expiry: the visitor is asked again")
    require(not any(r["analytics"] for r in t.requests[mark:]) and t.js(f"window['ga-disable-{GA_ID}']===true"), "expiry: analytics stays off")
    t.save_log("20-expired-withdrawal-no-resurrection")
    h.close(t)

    # 21. Cross tab, localStorage readable but unwritable: the shared fallback reconciles both ways ---------------------------
    a = h.tab("clear", stored="accepted", pre=IGN)
    a.goto(url)
    a.pump(1)
    b = h.tab("clear", fresh=False, pre=IGN)
    b.goto(h.base + "/about.html")
    b.pump(0.8)
    b.js("document.querySelector('[data-fcr-consent-open]').click()")
    b.pump(0.3)
    b.click('[data-fcr-consent="reject"]')
    a.pump(1.5)
    require(a.js(f"window['ga-disable-{GA_ID}']===true") and a.js("window.fcrConsent.decision()") == "rejected", "unwritable cross tab: withdrawal in tab B reaches tab A")
    n = a.js("window.dataLayer.length")
    a.js("window.gtag('event','x')")
    require(a.js("window.dataLayer.length") == n, "unwritable cross tab: tab A drops events after the withdrawal")
    a.js("document.querySelector('[data-fcr-consent-open]').click()")
    a.pump(0.3)
    a.click('[data-fcr-consent="accept"]')
    b.pump(1.5)
    require(b.js("window.fcrConsent.decision()") == "rejected", "unwritable cross tab: an acceptance that could not be saved does not reach tab B")
    b.js("window.gtag('event','y')")
    require(b.js("window.dataLayer.filter(e=>e[0]==='event').length") == 0, "unwritable cross tab: tab B keeps dropping events")
    require(FALLBACK in a.cookies() and a.js("window.fcrConsent.decision()") == "accepted", "unwritable cross tab: the withdrawal copy remains; tab A's acceptance is its own page view only")
    h.close(a)
    h.close(b)

    # 22. Cross tab with every channel unwritable: BroadcastChannel only ------------------------------------------------------
    BLOCK = IGN + ("Object.defineProperty(document,'cookie',{configurable:true,get(){throw new DOMException('b','SecurityError')},set(){throw new DOMException('b','SecurityError')}});"
                   "Object.defineProperty(window,'sessionStorage',{configurable:true,get(){throw new DOMException('b','SecurityError')}});")
    a = h.tab("clear", stored="accepted", pre=BLOCK)
    a.goto(url)
    a.pump(1)
    b = h.tab("clear", fresh=False, pre=BLOCK)
    b.goto(h.base + "/about.html")
    b.pump(0.8)
    b.js("document.querySelector('[data-fcr-consent-open]').click()")
    b.pump(0.3)
    b.click('[data-fcr-consent="reject"]')
    require(b.js("window.fcrConsent.persisted()") is False, "broadcast only: tab B reports the choice could not be saved")
    a.pump(1.5)
    require(a.js(f"window['ga-disable-{GA_ID}']===true"), "broadcast only: the withdrawal still reaches the live tab A")
    h.close(a)
    h.close(b)

    # 23. The footer control does not wait for the nav request --------------------------------------------------------------------
    t = h.tab("clear")
    t.hang = ["/partials/nav.html"]
    t.goto(h.base + "/contact.html", settle=0)   # has both a #site-nav and a #site-footer mount
    t.pump(1.5)
    require(t.js("document.getElementById('site-nav')!==null && document.getElementById('site-nav').innerHTML.trim()===''"), "stalled nav: the nav request really is held")
    require(t.js("document.querySelectorAll('[data-fcr-consent-open]').length") == 1 and
            t.js("!document.querySelector('[data-fcr-consent-open]').hidden"), "stalled nav: footer analytics control is visible and not waiting for the nav")
    require(t.banner_visible() or t.wait_banner(3) is not None, "stalled nav: banner still appears")
    t.js("document.querySelector('[data-fcr-consent-open]').click()")
    t.pump(0.3)
    require(t.banner_visible() and "not made" in t.js("document.getElementById('fcrConsentState').textContent"), "stalled nav: the footer control works")
    t.release()
    t.pump(0.5)
    h.close(t)

    if h.ads:
        # 24. The prompt returns whenever the CMP closes, however late (CMP opens after 32 seconds) ----------------------------------
        t = h.tab("absent", pre=("window.__fcFrom=Date.now()+32000;window.__fcTo=Date.now()+35500;"
                                 "Object.defineProperty(window,'__cmpVisible',{get:function(){return Date.now()>window.__fcFrom&&Date.now()<window.__fcTo;}});"
                                 "window.__tcfapi=function(c,v,cb){if(c==='ping')cb({cmpLoaded:true,cmpStatus:'loaded',displayStatus:window.__cmpVisible?'visible':'hidden'});};"))
        began = time.monotonic()
        t.goto(url, settle=0)
        require(t.wait_banner(4) is not None, "CMP after 32s: our banner appears first")
        t.pump(max(0, 33.8 - (time.monotonic() - began)))
        require(not t.banner_visible(), "CMP after 32s: banner steps aside once Google's interface opens, long after 30 seconds")
        require(t.stored() is None, "CMP after 32s: stepping aside is not a choice")
        back = t.wait_banner(8)
        require(back is not None, "CMP after 32s: banner returns when Google's interface closes")
        require(t.js("window.__overlap") <= 25, f"CMP after 32s: overlap bounded by the slow poll ({t.js('window.__overlap')} samples of 50ms)")
        require(t.js("document.querySelectorAll('#cookieBanner').length") == 1 and t.analytics_requests() == [], "CMP after 32s: one banner, no analytics")
        h.close(t)

        # 25. Exactly one ping outstanding and one scheduled poll, however late the CMP answers -----------------------------------------
        COUNT = ("window.__pings=0;window.__out=0;window.__maxOut=0;window.__pollMax=0;"
                 "(function(){var st=window.setTimeout,ct=window.clearTimeout,live={};"
                 "window.setTimeout=function(fn,ms){var id,w=fn,isPoll=typeof fn==='function'&&fn.name==='poll';"
                 "if(isPoll){w=function(){delete live[id];return fn.apply(this,arguments);};}"
                 "id=st.call(window,w,ms);if(isPoll){live[id]=1;window.__pollMax=Math.max(window.__pollMax,Object.keys(live).length);}return id;};"
                 "window.clearTimeout=function(id){delete live[id];return ct.call(window,id);};})();")
        for delay, seconds in (1300, 11), (3000, 14):
            stub = COUNT + ("window.__tcfapi=function(c,v,cb){if(c!=='ping')return;window.__pings++;window.__out++;window.__maxOut=Math.max(window.__maxOut,window.__out);"
                            f"setTimeout(function(){{window.__out--;cb({{cmpLoaded:true,cmpStatus:'loaded',displayStatus:'hidden'}});}},{delay});}};")
            t = h.tab("absent", pre=stub)
            t.goto(url, settle=0)
            require(t.wait_banner(5) is not None, f"slow CMP ({delay}ms answers): banner appears")
            t.pump(seconds)
            maxout, pings, pollmax = t.js("window.__maxOut"), t.js("window.__pings"), t.js("window.__pollMax")
            require(maxout == 1, f"slow CMP ({delay}ms answers): never more than one outstanding ping ({maxout})")
            require(pollmax == 1, f"slow CMP ({delay}ms answers): never more than one scheduled poll ({pollmax})")
            require(pings <= seconds * 1000 // delay + 3, f"slow CMP ({delay}ms answers): ping count stays linear in time ({pings} in {seconds}s)")
            require(t.js("document.querySelectorAll('#cookieBanner').length") == 1 and t.banner_visible(), f"slow CMP ({delay}ms answers): one banner, still showing")
            t.save_log(f"25-slow-cmp-{delay}ms")
            h.close(t)

    # 26. Expiry is enforced in a page nobody touches ---------------------------------------------------------------------------------
    for decision in ("accepted", "rejected"):
        t = h.tab("clear", stored=f"age:{decision}:179.99996")   # about 3.4 seconds of life left
        t.goto(url, settle=0)
        t.pump(1.2)
        if decision == "accepted":
            require(any("gtag/js" in r["url"] for r in t.requests), "active expiry: the nearly expired acceptance is honoured while valid")
        require(not t.banner_visible(), f"active expiry ({decision}): no banner while the record is still valid")
        t.pump(5)                                                  # no focus, no visibility change, no click
        require(t.js("window.fcrConsent.decision()") is None, f"active expiry ({decision}): decision becomes null on its own")
        require(t.js(f"window['ga-disable-{GA_ID}']===true"), f"active expiry ({decision}): collection stopped")
        n = t.js("window.dataLayer.length")
        t.js("window.gtag('event','after_expiry')")
        require(t.js("window.dataLayer.length") == n, f"active expiry ({decision}): later events dropped")
        require(t.banner_visible() and t.js("document.querySelectorAll('#cookieBanner').length") == 1, f"active expiry ({decision}): the visitor is asked again")
        h.close(t)

    # 27. An acceptance that localStorage cannot hold is page view only and is not copied anywhere ---------------------------------------
    t = h.tab("clear", pre=IGN)
    t.goto(url, settle=0)
    t.wait_banner(4)
    t.click('[data-fcr-consent="accept"]')
    t.pump(1)
    require(t.stored() is None and FALLBACK not in t.cookies(), "unsaved acceptance: not in localStorage, not in a cookie")
    require(t.js(f"sessionStorage.getItem('{FALLBACK}')") is None, "unsaved acceptance: not in sessionStorage")
    mark = len(t.requests)
    t.goto(h.base + "/index.html", settle=0)
    require(t.wait_banner(4) is not None and not any(r["analytics"] for r in t.requests[mark:]), "unsaved acceptance: the next page asks again and collects nothing")
    h.close(t)

    # 28. An accepted fallback copy is not a decision --------------------------------------------------------------------------------
    for where, script in (("cookie", f"document.cookie='{FALLBACK}='+encodeURIComponent('accepted.'+(Date.now()-1000))+'; path=/';"),
                          ("sessionStorage", f"try{{sessionStorage.setItem('{FALLBACK}','accepted.'+(Date.now()-1000));}}catch(e){{}}")):
        t = h.tab("clear", pre=script)
        t.goto(url, settle=0)
        require(t.wait_banner(4) is not None, f"accepted fallback in {where}: the visitor is still asked")
        require(t.js("window.fcrConsent.decision()") is None and t.analytics_requests() == [], f"accepted fallback in {where}: no decision, no analytics")
        h.close(t)
    # a persisted withdrawal in one tab reaches a tab that cannot read any storage, through the broadcast alone
    a = h.tab("clear", stored="accepted", pre="")
    a.goto(url)
    a.pump(1)
    b = h.tab("clear", fresh=False)
    b.goto(h.base + "/about.html")
    b.pump(0.8)
    a.js("(()=>{const o=Storage.prototype.getItem;Storage.prototype.getItem=function(){throw new DOMException('b','SecurityError')};Object.defineProperty(document,'cookie',{configurable:true,get(){throw new DOMException('b','SecurityError')},set(){}});0})()")
    b.js("document.querySelector('[data-fcr-consent-open]').click()")
    b.pump(0.3)
    b.click('[data-fcr-consent="reject"]')
    require(b.js("window.fcrConsent.persisted()") is True, "broadcast of a persisted withdrawal: tab B saved it normally")
    a.pump(1.5)
    require(a.js("window.fcrConsent.decision()") == "rejected" and a.js(f"window['ga-disable-{GA_ID}']===true"), "broadcast of a persisted withdrawal: tab A, which can read no storage, still stops")
    h.close(a)
    h.close(b)

    # 13. Static: no page keeps the old loader or banner ---------------------------------------------------
    stale = [p.name for p in ROOT.glob("*.html")
             if re.search(r"googletagmanager\.com/gtag/js|id=\"cookieBanner\"|acceptCookies|rejectCookies", p.read_text(encoding="utf-8"))]
    require(stale == [], f"no page still loads gtag.js directly or carries an inline banner ({stale})")


if __name__ == "__main__":
    run()
