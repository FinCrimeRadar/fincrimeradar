#!/usr/bin/env python3
"""Advertising consent disabled (as shipped), verified on the real hostname.

https://fincrimeradar.org is answered from local files by request interception; nothing leaves the
machine. Checks, at desktop and mobile widths: no request to Google's consent tool or any advertising
host on any page, no FCCDCF cookie created, an existing FCCDCF cookie expired without touching other
cookies, and analytics consent across two tabs."""
from __future__ import annotations

import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_cookie_consent_browser as T  # noqa: E402

SITE = "https://" + T.SITE_HOST
AD_HOSTS = re.compile(r"^https?://[^/]*(fundingchoicesmessages\.google\.com|doubleclick\.net|googlesyndication\.com|"
                      r"googleadservices\.com|adtrafficquality\.google|adservice\.google\.com|2mdn\.net)[/:]")
PAGES = sorted(p.relative_to(T.ROOT).as_posix() for pattern in ("*.html", "delta/*.html") for p in T.ROOT.glob(pattern))
ARTICLE = "/aml-guide-part1.html"


def cookie_names(tab: T.Tab) -> list[str]:
    return [c["name"] for c in tab.call("Network.getAllCookies")["cookies"]]  # names only, values are never read out


def seed(tab: T.Tab, name: str, domain: str) -> None:
    tab.call("Network.setCookie", {"name": name, "value": "test-only", "domain": domain, "path": "/", "expires": time.time() + 86400})


def ad_requests(tab: T.Tab) -> list[str]:
    return [r["url"] for r in tab.requests if AD_HOSTS.match(r["url"])]


def main() -> None:
    h = T.Harness()
    req = T.require
    try:
        for width, label in ((1280, "desktop"), (390, "mobile")):
            # an existing visitor's cookie, in both forms it could take, plus cookies that must survive
            for domain in ("." + T.SITE_HOST, T.SITE_HOST):
                t = h.tab(width=width)
                for name in ("FCCDCF", "keep_me", "_gcl_au"):
                    seed(t, name, domain)
                req("FCCDCF" in cookie_names(t), f"{label}: setup, FCCDCF exists for {domain}")
                t.goto(SITE + ARTICLE, settle=1.0)
                names = cookie_names(t)
                req("FCCDCF" not in names, f"{label}: existing FCCDCF ({domain}) is expired on return")
                req("keep_me" in names and "_gcl_au" in names, f"{label}: other cookies are untouched ({names})")
                req(not ad_requests(t) and t.exceptions == [], f"{label}: no consent tool or advertising request, no script error")
                h.close(t)

            # first visit, analytics consent, two tabs
            a = h.tab(width=width)
            a.call("Storage.clearDataForOrigin", {"origin": SITE, "storageTypes": "all"})  # the harness only clears the local origin
            a.goto(SITE + ARTICLE, settle=1.0)
            req(a.banner_visible(), f"{label}: banner shows on first visit")
            req(not a.analytics_requests(), f"{label}: no analytics request before a choice")
            b = h.tab(width=width, fresh=False)
            b.goto(SITE + "/about.html", settle=1.0)
            b.click('[data-fcr-consent="accept"]')
            a.pump(1.5)
            req(not a.banner_visible() and any("gtag/js" in r["url"] for r in a.requests), f"{label}: acceptance in tab B closes tab A's banner and starts analytics")
            b.js("document.querySelector('[data-fcr-consent-open]').click()")
            b.pump(0.3)
            b.click('[data-fcr-consent="reject"]')
            a.pump(1.5)
            req(a.js(f"window['ga-disable-{T.GA_ID}']===true"), f"{label}: withdrawal in tab B stops analytics in tab A")
            req(not any(n.startswith("_ga") for n in cookie_names(a)), f"{label}: analytics cookies removed")
            req("FCCDCF" not in cookie_names(a), f"{label}: no FCCDCF created")
            req(not ad_requests(a) + ad_requests(b), f"{label}: no consent tool or advertising request across both tabs")
            h.close(a)
            h.close(b)

            # every page
            t = h.tab(width=width)
            offenders, unloaded = {}, []
            for page in PAGES:
                t.requests.clear()
                t.goto(f"{SITE}/{page}", settle=0.3)
                if not any(r["url"] == f"{SITE}/{page}" for r in t.requests):
                    unloaded.append(page)
                if ad_requests(t):
                    offenders[page] = ad_requests(t)
            req(not unloaded, f"{label}: every page was actually loaded ({unloaded[:5]})")
            req(not offenders, f"{label}: {len(PAGES)} pages make no consent tool or advertising request ({list(offenders.items())[:3]})")
            req("FCCDCF" not in cookie_names(t), f"{label}: no FCCDCF after visiting every page")
            h.close(t)
    finally:
        h.stop()
    print(f"\n{len(T.PASSES)} checks passed, {len(T.FAILURES)} failed; {len(PAGES)} pages swept per width")
    sys.exit(1 if T.FAILURES else 0)


if __name__ == "__main__":
    main()
