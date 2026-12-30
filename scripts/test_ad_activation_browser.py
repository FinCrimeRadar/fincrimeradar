#!/usr/bin/env python3
"""Headless Chrome regression for the prepared, still disabled, ad loader (scripts/ad_activation/fcr-ads.js).

Works on a temporary COPY of the site with activation applied (enabled, a dummy slot id), so the real repository
stays ad free. Every request to another host is intercepted by the consent harness and stubbed, so no request
reaches Google. Covers acceptance, rejection, withdrawal, re-acceptance, and an unavailable, stub, silent,
throwing or half-decided CMP, plus a page outside the allowlist and independence from the analytics consent record.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
import test_cookie_consent_browser as T  # noqa: E402

PAGE = "aml-guide-part1.html"
OUTSIDE = "tm-guide.html"
AD = "googlesyndication.com"


def stub(extra: str = "") -> str:
    return ("window.__tcfL=[];window.__tcfD=null;window.__tcfapi=function(c,v,cb){if(c==='ping'){cb({gdprApplies:true,cmpLoaded:true,cmpStatus:'loaded',displayStatus:'hidden'});}"
            "else if(c==='addEventListener'){__tcfL.push(cb);if(__tcfD)cb(Object.assign({listenerId:1},__tcfD),true);}};"
            "window.__tcfSet=function(d){__tcfD=d;__tcfL.forEach(function(cb){cb(Object.assign({listenerId:1},d),true);});};" + extra)


def tc(purpose1: bool | None, event: str = "useractioncomplete", status: str = "loaded", gdpr: bool | None = True) -> str:
    d: dict = {"cmpStatus": status, "eventStatus": event, "purpose": {"consents": {"1": purpose1}}}
    if gdpr is not None:
        d["gdprApplies"] = gdpr
    return f"__tcfSet({json.dumps(d)})"


def build() -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="fcr-ads-site-"))
    site = tmp / "site"
    shutil.copytree(REPO, site, ignore=shutil.ignore_patterns(".git", "node_modules", "reports", "docs", ".claude", ".codex", "*.png", "*.jpg", "*.webp", "tests"))
    cfg = json.loads((site / "data/ad_activation.json").read_text(encoding="utf-8"))
    cfg.update(enabled=True, slot_id="1234567890")
    (site / "data/ad_activation.json").write_text(json.dumps(cfg), encoding="utf-8")
    subprocess.run(["node", "scripts/ad_activation.mjs", "apply", "--confirm-authorised"], cwd=site, check=True, capture_output=True)
    return site


def state(tab: T.Tab) -> dict:
    return tab.js("({s:(window.fcrAds||{}).status,l:(window.fcrAds||{}).loaded,box:!!document.querySelector('aside.fcr-ad'),"
                  "before:(function(){var b=document.querySelector('aside.fcr-ad');return !!b&&b.nextElementSibling===document.getElementById('sources');})(),"
                  "decision:window.fcrConsent&&window.fcrConsent.decision()})")


def ads(tab: T.Tab) -> int:
    return len([r for r in tab.requests if AD in r["url"]])


def scenario(h: T.Harness, name: str, pre: str, actions: list[tuple[str, float]], page: str = PAGE, cmp: str = "absent") -> tuple[T.Tab, dict]:
    tab = h.tab(cmp=cmp, pre=pre)
    tab.goto(h.base + "/" + page, settle=0.5)
    for js, wait in actions:
        if js:
            tab.js(js)
        tab.pump(wait)
    s = state(tab)
    print(f"{name}: {s} ad_requests={ads(tab)}")
    return tab, s


def run() -> None:
    site = build()
    T.ROOT = site
    h = T.Harness()
    req = T.require
    try:
        t, s = scenario(h, "before any decision", stub(), [("", 0.5)])
        req(s["s"] == "waiting" and not s["box"] and ads(t) == 0, "no ad unit and no Google ad request before a decision")
        req(not t.analytics_requests(), "no analytics request before a decision")

        t, s = scenario(h, "acceptance", stub(), [(tc(True), 0.6)])
        req(s["s"] == "shown" and s["box"] and s["before"] and ads(t) == 1, "acceptance shows one unit before Sources and requests ad script once")
        req(t.js("document.querySelector('aside.fcr-ad').getAttribute('aria-label')") == "Advertisement" and "Advertisement" in t.js("document.querySelector('aside.fcr-ad').textContent"), "unit is labelled Advertisement")
        req(t.js("(function(){var i=document.querySelector('aside.fcr-ad ins');return i.getAttribute('data-ad-slot')==='1234567890'&&i.getAttribute('data-ad-client')==='ca-pub-1158691611711023';})()"), "unit carries the configured client and slot")
        req(s["decision"] is None and not t.analytics_requests(), "ad acceptance does not touch the analytics consent record or load analytics")
        req(t.js("(window.adsbygoogle||[]).length") == 1, "exactly one explicit unit was pushed, no page level call")

        t, s = scenario(h, "rejection", stub(), [(tc(False), 0.6)])
        req(s["s"] == "declined" and not s["box"] and ads(t) == 0, "rejection shows no unit and sends no ad request")

        t, s = scenario(h, "withdrawal", stub(), [(tc(True), 0.5), (tc(False), 0.6)])
        req(s["s"] == "withdrawn" and not s["box"] and ads(t) == 1, "withdrawal removes the unit and makes no further ad request")
        t.js(tc(True)); t.pump(0.6)
        s2 = state(t)
        req(s2["s"] == "shown" and s2["box"] and ads(t) == 1 and t.js("(window.adsbygoogle||[]).length") == 2, "re-acceptance shows a unit again without reloading the ad script")

        t, s = scenario(h, "CMP unavailable", "", [("", 5.8)])
        req(s["s"] == "unavailable" and not s["box"] and ads(t) == 0, "absent CMP fails closed")
        t, s = scenario(h, "CMP throws", "window.__tcfapi=function(){throw new Error('broken');};", [("", 0.8)])
        req(s["s"] == "unavailable" and ads(t) == 0, "throwing CMP fails closed")
        t, s = scenario(h, "CMP silent", "window.__tcfapi=function(){};", [("", 1.0)])
        req(s["s"] == "waiting" and not s["box"] and ads(t) == 0, "silent CMP never loads an ad")
        t, s = scenario(h, "CMP stub", stub(), [(tc(True, status="stub"), 0.6)])
        req(not s["box"] and ads(t) == 0, "a stub CMP status is not consent")
        t, s = scenario(h, "banner shown, no decision yet", stub(), [(tc(True, event="cmpuishown"), 0.6)])
        req(not s["box"] and ads(t) == 0, "event cmpuishown is not a decision")
        t, s = scenario(h, "gdpr unknown", stub(), [(tc(True, gdpr=None), 0.6)])
        req(not s["box"] and ads(t) == 0, "unknown gdprApplies fails closed")
        t, s = scenario(h, "gdpr not applicable", stub(), [(tc(None, gdpr=False), 0.6)])
        req(s["s"] == "shown" and ads(t) == 1, "loaded CMP reporting gdprApplies false permits the unit")
        t, s = scenario(h, "late consent after rejection", stub(), [(tc(False), 0.4), (tc(True), 0.6)])
        req(s["s"] == "shown" and ads(t) == 1, "a later acceptance after a rejection shows the unit")

        t, s = scenario(h, "page outside allowlist", stub(), [(tc(True), 0.6)], page=OUTSIDE)
        req(s.get("s") is None and not s["box"] and ads(t) == 0 and t.js("!document.querySelector('script[src*=\"fcr-ads\"]')"), "a page outside the allowlist carries no loader and makes no ad request")
    finally:
        h.stop()
        shutil.rmtree(site.parent, ignore_errors=True)
    print(f"\n{len(T.PASSES)} checks passed, {len(T.FAILURES)} failed")
    sys.exit(1 if T.FAILURES else 0)


if __name__ == "__main__":
    run()
