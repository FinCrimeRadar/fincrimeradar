#!/usr/bin/env python3
"""Headless Chrome checks for the shared footer privacy controls and the contact page.
Advertising privacy link: removed while advertising consent is disabled (restore it, with its tests, at activation).
Analytics preferences: left aligned with neighbouring links, grouped beside the other privacy controls.
Contact page: no form, no request to /api/subscribe, direct email only."""
from __future__ import annotations
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_cookie_consent_browser as T  # noqa: E402

INLINE = "tm-guide.html"          # rich inline footer
PARTIAL = "aml-guide-part1.html"  # shared partial footer
NO_AD_LINK = ("!document.querySelector('[data-fcr-ad-prefs]')&&!/Privacy and cookie settings|showRevocationMessage/.test(document.body.innerHTML)")


def main() -> None:
    h = T.Harness()
    req = T.require
    try:
        for page in (INLINE, PARTIAL):
            t = h.tab()
            t.goto(h.base + "/" + page, settle=1.0); t.pump(1.0)
            req(t.js(NO_AD_LINK), f"{page}: no advertising privacy link")
            req(t.js("!document.querySelector('[data-fcr-consent-open]').hidden"), f"{page}: Analytics preferences stays available")
            h.close(t)

        for width in (1280, 390):
            t = h.tab(width=width)
            t.goto(h.base + "/" + INLINE, settle=1.0); t.pump(1.0)
            r = t.js("(function(){var b=document.querySelector('[data-fcr-consent-open]');var p=b.previousElementSibling;var n=b.nextElementSibling;var l=function(e){return Math.round(e.getBoundingClientRect().left);};return {b:l(b),p:l(p),n:l(n),pt:p.textContent.trim(),nt:n.textContent.trim(),ptxt:getComputedStyle(b).textAlign};})()")
            req(r["b"] == r["p"] == r["n"], f"inline footer @{width}: Analytics preferences left aligned with neighbours ({r})")
            h.close(t)

        t = h.tab()
        t.goto(h.base + "/" + PARTIAL, settle=1.0); t.pump(0.8)
        order = t.js("[...document.querySelectorAll('.site-footer-links > *')].filter(e=>!e.hidden).map(e=>e.textContent.trim())")
        req(order[-2:] == ["Privacy", "Analytics preferences"] or order[-1] == "Analytics preferences" and "Privacy" in order[-3:], f"partial footer groups Privacy beside Analytics preferences ({order})")
        req(t.js("[...document.querySelectorAll('.site-footer-links > *')].filter(e=>!e.hidden).every(e=>getComputedStyle(e).marginLeft==='0px')"), "partial footer: every control, including Analytics preferences, has the same zero left margin, so they share one left edge")
        t.js("document.querySelector('[data-fcr-consent-open]').focus()")
        req(t.js("document.activeElement===document.querySelector('[data-fcr-consent-open]')"), "Analytics preferences is keyboard focusable")
        h.close(t)

        t = h.tab()
        t.goto(h.base + "/contact.html", settle=1.0); t.pump(0.8)
        req(t.js("document.querySelectorAll('form,input,textarea,select').length") == 0, "contact page has no form controls")
        req(t.js("!!document.querySelector('a[href=\"mailto:hello@fincrimeradar.org\"]')"), "contact page offers a direct email link")
        req(not [r for r in t.requests if "/api/subscribe" in r["url"]], "contact page makes no request to /api/subscribe")
        for p in ("tm-guide.html", "index.html", "knowledge.html"):
            t2 = h.tab()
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
