#!/usr/bin/env python3
"""Headless Chrome checks for the shared footer privacy controls and the contact page.
Google advertising preferences link: hidden unless Google's tool can answer, shown when it can, never silent.
Analytics preferences: left aligned with neighbouring links, grouped beside the other privacy controls.
Contact page: no form, no request to /api/subscribe, direct email only."""
from __future__ import annotations
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_cookie_consent_browser as T  # noqa: E402

GF = "window.googlefc={callbackQueue:[],showRevocationMessage:function(){window.__fcRevoked=true;}};window.__tcfapi=function(c,v,cb){if(c==='ping')cb({gdprApplies:true,cmpLoaded:true,cmpStatus:'loaded',displayStatus:'hidden'});};"
GF_LATE = "setTimeout(function(){" + GF + "},4000);"
INLINE = "tm-guide.html"          # rich inline footer
PARTIAL = "aml-guide-part1.html"  # shared partial footer
LINK = "document.querySelector('[data-fcr-ad-prefs]')"


def vis(tab: T.Tab) -> bool:
    return bool(tab.js(f"(function(){{var l={LINK};return !!l&&!l.hidden&&l.getBoundingClientRect().width>0;}})()"))


def main() -> None:
    h = T.Harness()
    req = T.require
    try:
        for page in (INLINE, PARTIAL):
            t = h.tab(cmp="absent", pre="")
            t.goto(h.base + "/" + page, settle=1.0); t.pump(1.0)
            req(not vis(t), f"{page}: Google preferences link is hidden when Google's tool is unavailable")
            req(t.js("document.querySelectorAll('[data-fcr-ad-prefs]').length") == 1, f"{page}: exactly one Google preferences link")
            req(t.js("!document.querySelector('[data-fcr-consent-open]').hidden"), f"{page}: Analytics preferences stays available")
            h.close(t)

            t = h.tab(cmp="absent", pre=GF)
            t.goto(h.base + "/" + page, settle=1.0); t.pump(1.0)
            req(vis(t), f"{page}: Google preferences link is shown when Google's tool can answer")
            t.js(f"{LINK}.click()"); t.pump(0.3)
            req(t.js("window.googlefc.callbackQueue.length") == 1, f"{page}: the link hands the message request to Google's tool")
            h.close(t)

            t = h.tab(cmp="absent", pre=GF_LATE)
            t.goto(h.base + "/" + page, settle=0.5)
            req(not vis(t), f"{page}: hidden while Google's tool is still loading")
            t.pump(5.0)
            req(vis(t), f"{page}: appears once Google's tool loads late")
            h.close(t)

        # Race: Google's tool is ready first, the shared footer arrives 3 s later (slow partial fetch).
        slow = "var _f=window.fetch;window.fetch=function(u){var a=arguments;if(String(u).indexOf('partials/footer.html')>=0){return new Promise(function(r){setTimeout(function(){r(_f.apply(window,a));},3000);});}return _f.apply(window,a);};"
        t = h.tab(cmp="absent", pre=GF + slow)
        t.goto(h.base + "/" + PARTIAL, settle=0.5)
        req(t.js("document.querySelectorAll('[data-fcr-ad-prefs]').length") == 0, "race: footer has not arrived yet")
        t.pump(4.5)
        req(vis(t), "race: link is shown when the footer arrives after Google's tool was already ready")
        h.close(t)
        t = h.tab(cmp="absent", pre=slow)
        t.goto(h.base + "/" + PARTIAL, settle=0.5); t.pump(4.5)
        req(t.js("document.querySelectorAll('[data-fcr-ad-prefs]').length") == 1 and not vis(t), "race: late footer without Google's tool keeps the link hidden")
        h.close(t)

        for width in (1280, 390):
            t = h.tab(cmp="absent", pre=GF, width=width)
            t.goto(h.base + "/" + INLINE, settle=1.0); t.pump(1.0)
            r = t.js("(function(){var b=document.querySelector('[data-fcr-consent-open]');var p=b.previousElementSibling;var n=b.nextElementSibling;var l=function(e){return Math.round(e.getBoundingClientRect().left);};return {b:l(b),p:l(p),n:l(n),pt:p.textContent.trim(),nt:n.textContent.trim(),ptxt:getComputedStyle(b).textAlign};})()")
            req(r["b"] == r["p"] == r["n"], f"inline footer @{width}: Analytics preferences left aligned with neighbours ({r})")
            req(r["pt"] == "Privacy and cookie settings", f"inline footer @{width}: privacy controls are adjacent (Google link then Analytics)")
            h.close(t)

        t = h.tab(cmp="absent", pre="")
        t.goto(h.base + "/" + PARTIAL, settle=1.0); t.pump(0.8)
        order = t.js("[...document.querySelectorAll('.site-footer-links > *')].filter(e=>!e.hidden).map(e=>e.textContent.trim())")
        req(order[-2:] == ["Privacy", "Analytics preferences"] or order[-1] == "Analytics preferences" and "Privacy" in order[-3:], f"partial footer groups Privacy beside Analytics preferences ({order})")
        req(t.js("[...document.querySelectorAll('.site-footer-links > *')].filter(e=>!e.hidden).every(e=>getComputedStyle(e).marginLeft==='0px')"), "partial footer: every control, including Analytics preferences, has the same zero left margin, so they share one left edge")
        t.js("document.querySelector('[data-fcr-consent-open]').focus()")
        req(t.js("document.activeElement===document.querySelector('[data-fcr-consent-open]')"), "Analytics preferences is keyboard focusable")
        h.close(t)

        t = h.tab(cmp="absent", pre="")
        t.goto(h.base + "/contact.html", settle=1.0); t.pump(0.8)
        req(t.js("document.querySelectorAll('form,input,textarea,select').length") == 0, "contact page has no form controls")
        req(t.js("!!document.querySelector('a[href=\"mailto:hello@fincrimeradar.org\"]')"), "contact page offers a direct email link")
        req(not [r for r in t.requests if "/api/subscribe" in r["url"]], "contact page makes no request to /api/subscribe")
        for p in ("tm-guide.html", "index.html", "knowledge.html"):
            t2 = h.tab(cmp="absent", pre="")
            t2.goto(h.base + "/" + p, settle=1.0)
            req(t2.js("(function(){var t=document.body.innerText;return /Subscribe to receive|By subscribing you ask us/.test(t)&&!!document.querySelector('a[href=\"/privacy.html\"]')&&[...document.querySelectorAll('a[href=\"/privacy.html\"]')].some(a=>/Privacy Policy/.test(a.textContent)&&a.closest('div[style*=\"border-radius:10px\"],.newsletter'));})()"), f"{p}: signup control has subscription wording and a Privacy Policy link beside it")
            h.close(t2)
        req("Send message" not in t.js("document.body.innerText"), "contact page no longer offers a send message form")
        h.close(t)
    finally:
        h.stop()
    print(f"\n{len(T.PASSES)} checks passed, {len(T.FAILURES)} failed")
    sys.exit(1 if T.FAILURES else 0)


if __name__ == "__main__":
    main()
