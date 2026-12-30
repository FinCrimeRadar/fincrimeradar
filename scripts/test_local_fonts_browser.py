#!/usr/bin/env python3
"""Headless Chrome: pages load their typefaces from /fonts/ and make no request to Google Fonts."""
from __future__ import annotations
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_cookie_consent_browser as T  # noqa: E402

PAGES = ["index.html", "tm-guide.html", "aml-guide-part1.html", "contact.html", "privacy.html", "scenario-lab.html",
         "gambling-white-label-blind-spot-guide.html", "failure-to-prevent-fraud-evidence-essay.html", "fincrime-week.html"]
EXPECT = {"index.html": {"Playfair Display", "DM Sans", "Inter"}, "aml-guide-part1.html": {"Playfair Display", "DM Sans"}}


def main() -> None:
    h = T.Harness()
    try:
        for p in PAGES:
            t = h.tab(cmp="absent", pre="")
            t.goto(h.base + "/" + p, settle=2.0); t.pump(1.0)
            urls = [r["url"] for r in t.requests] + list(t.js("performance.getEntriesByType('resource').map(e=>e.name)"))
            T.require(not [u for u in urls if "fonts.googleapis.com" in u or "fonts.gstatic.com" in u], f"{p}: no request to Google Fonts")
            T.require(any(u.endswith("/fonts/fonts.css") for u in urls), f"{p}: loads /fonts/fonts.css")
            T.require(not t.js("!!document.querySelector('link[href*=\"fonts.googleapis\"],link[href*=\"fonts.gstatic\"]')"), f"{p}: no Google Fonts link in markup")
            loaded = set(t.js("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family.replace(/\"/g,''))"))
            T.require(bool(loaded), f"{p}: at least one local font face loaded ({sorted(loaded)})")
            for fam in EXPECT.get(p, ()):
                T.require(fam in loaded, f"{p}: {fam} loaded from /fonts/")
            h.close(t)
    finally:
        h.stop()
    print(f"\n{len(T.PASSES)} checks passed, {len(T.FAILURES)} failed")
    sys.exit(1 if T.FAILURES else 0)


if __name__ == "__main__":
    main()
