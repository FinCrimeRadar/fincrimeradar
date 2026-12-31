#!/usr/bin/env python3
"""Withdrawal against a tag that queues events and sends them later.

The real gtag.js builds a page view at load for a returning visitor and sends it about five seconds
later without re-checking ga-disable or consent. The stand-in here does the same, over every transport
a tag could use. The requirement: no measurement request is initiated after a withdrawal. Requests
initiated before it are expected. Nothing leaves the machine.

The real tag is checked separately by scripts/verify_deployment_consent.py."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_cookie_consent_browser as T  # noqa: E402

SEND_AFTER_MS = 5000
T.GTAG_STUB = """(function(){
  if (window['ga-disable-%s']) return;  // checked when the hit is built, never again
  var url = 'https://region1.google-analytics.com/g/collect?via=';
  setTimeout(function(){
    fetch(url + 'fetch', {method: 'POST', mode: 'no-cors', keepalive: true}).catch(function(){});
    navigator.sendBeacon(url + 'beacon');
    var x = new XMLHttpRequest(); x.open('POST', url + 'xhr'); try { x.send(); } catch (e) {}
    new Image().src = url + 'image';
  }, %d);
})();""" % (T.GA_ID, SEND_AFTER_MS)

DELAYS = (0.1, 0.5, 1, 2, 4, 6)
PAGE, OTHER = "/aml-guide-part1.html", "/about.html"
TRANSPORTS = {"fetch", "beacon", "xhr", "image"}

_intercept = T.Tab._intercept


def intercept(tab, params):
    if getattr(tab, "slow", False) and "gtag/js" in params["request"]["url"]:
        tab.held_tag = params  # the tag script is still on its way
        return
    _intercept(tab, params)


T.Tab._intercept = intercept


def hits(tab, since=0):
    return [r["url"].split("via=")[-1] for r in tab.requests[since:] if "/g/collect" in r["url"]]


def withdraw(tab):
    tab.js("document.querySelector('[data-fcr-consent-open]').click()")
    tab.pump(0.05)
    tab.js("document.querySelector('[data-fcr-consent=\"reject\"]').click()")


def accept(tab):
    tab.js("document.querySelector('[data-fcr-consent-open]').click()")
    tab.pump(0.05)
    tab.js("document.querySelector('[data-fcr-consent=\"accept\"]').click()")


def returning(h, url=PAGE, **kwargs):
    """A returning, accepted visitor on a freshly loaded page; time zero is the load."""
    tab = h.tab(stored="accepted", **kwargs)
    tab.goto(h.base + url, settle=0)
    return tab


def scenarios(h):
    req = T.require

    t = returning(h)
    t.pump(SEND_AFTER_MS / 1000 + 1.5)
    req(set(hits(t)) == TRANSPORTS, f"control: without a withdrawal the queued send happens on every transport ({hits(t)})")
    h.close(t)

    for delay in DELAYS:
        t = returning(h)
        t.pump(delay)
        before, mark = hits(t), len(t.requests)
        withdraw(t)
        t.pump(max(SEND_AFTER_MS / 1000 - delay, 0) + 1.5)
        req(not hits(t, mark), f"same tab, {delay}s: nothing initiated after withdrawal (before: {len(before)}, after: {hits(t, mark)})")
        if delay * 1000 > SEND_AFTER_MS:
            req(set(before) == TRANSPORTS, f"same tab, {delay}s: the send due before the withdrawal had already gone ({before})")
        h.close(t)

        a = returning(h)
        b = h.tab(fresh=False)
        b.goto(h.base + OTHER, settle=0)
        a.pump(delay)
        b.pump(0.05)  # read what either tab has already sent, so it is not counted as sent after the click
        a.pump(0.05)
        mark_a, mark_b = len(a.requests), len(b.requests)
        withdraw(b)
        a.pump(max(SEND_AFTER_MS / 1000 - delay, 0) + 1.5)
        b.pump(1.5)
        req(not hits(a, mark_a) and not hits(b, mark_b), f"cross tab, {delay}s: nothing initiated after withdrawal ({hits(a, mark_a)}, {hits(b, mark_b)})")
        h.close(a)
        h.close(b)

    # slow tag: withdrawn while the script is still loading
    t = h.tab(stored="accepted")
    t.slow = True
    t.call("Page.navigate", {"url": h.base + PAGE})  # goto would wait for the held script
    t.pump(2)
    req(hasattr(t, "held_tag"), "slow tag: the tag request is being held")
    withdraw(t)
    t.slow = False
    _intercept(t, t.held_tag)
    t.pump(SEND_AFTER_MS / 1000 + 1.5)
    req(not hits(t), f"slow tag: a tag arriving after the withdrawal sends nothing ({hits(t)})")
    h.close(t)

    # acceptance again, on the same page and then the next
    t = returning(h)
    t.pump(1)
    withdraw(t)
    accept(t)
    mark = len(t.requests)
    t.pump(SEND_AFTER_MS / 1000 + 1.5)
    req(not hits(t, mark), f"re-accept on the same page: the withdrawn page's queued send stays blocked ({hits(t, mark)})")
    req(t.js("window.fcrConsent.decision()") == "accepted", "re-accept: the choice is stored")
    t.goto(h.base + OTHER, settle=0)
    mark = len(t.requests)
    t.pump(SEND_AFTER_MS / 1000 + 1.5)
    req(set(hits(t, mark)) == TRANSPORTS, f"re-accept: analytics resumes on the next page ({hits(t, mark)})")
    h.close(t)

    # the site's own connections still work on a withdrawn page
    t = returning(h)
    t.pump(1)
    withdraw(t)
    for url in ("/sitemap.xml", "https://fincrimeradar-api.onrender.com/api/health"):
        req(t.js(f"fetch('{url}', {{mode: 'no-cors'}}).then(() => true, () => false)") is True, f"withdrawn page can still reach {url}")
    req(t.exceptions == [], f"withdrawal raises no script error ({t.exceptions})")
    h.close(t)

    # back to the earlier page after withdrawing on a later one
    t = returning(h)
    t.pump(1)
    t.goto(h.base + OTHER, settle=0.5)
    withdraw(t)
    mark = len(t.requests)
    t.js("history.back()")
    t.pump(SEND_AFTER_MS / 1000 + 2)
    req(not hits(t, mark), f"history: nothing initiated after going back ({hits(t, mark)})")
    h.close(t)


def main() -> None:
    h = T.Harness()
    try:
        scenarios(h)
    finally:
        h.stop()
    print(f"\n{len(T.PASSES)} checks passed, {len(T.FAILURES)} failed")
    sys.exit(1 if T.FAILURES else 0)


if __name__ == "__main__":
    main()
