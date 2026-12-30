#!/usr/bin/env python3
"""Weekly digest safety tests. No network: requests.post is replaced by a function that fails the test if called."""
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import send_weekly_digest as d  # noqa: E402


def no_network(*a, **k):
    raise AssertionError("the digest tests must never call the network")


class DigestTests(unittest.TestCase):
    def test_built_digest_passes_its_own_check(self):
        self.assertEqual(d.check_digest_html(d.build_digest_html()), [])

    def test_unsubscribe_placeholder_and_privacy_link_present(self):
        html = d.build_digest_html()
        self.assertEqual(html.count('href="{{ unsubscribe }}"'), 1)
        self.assertIn("https://fincrimeradar.org/privacy.html", html)

    def test_no_screening_promotion_anywhere(self):
        html = d.build_digest_html().lower()
        for bad in ("screen.html", "try the screening tool", "real-time", "live tool", "live screening", "live comparison", "40+ global lists", "no sign-up required"):
            self.assertNotIn(bad, html, bad)

    def test_guide_library_has_no_live_tool_claims(self):
        for g in d.GUIDE_LIBRARY:
            self.assertNotRegex(g["hook"], r"(?i)live tool|live comparison|live screening|real-time")

    def test_check_flags_missing_unsubscribe_and_screening_links(self):
        self.assertTrue(any("unsubscribe" in p for p in d.check_digest_html("<p>hello</p>")))
        bad = d.build_digest_html().replace("</body>", '<a href="https://fincrimeradar.org/screen.html">Try the screening tool</a></body>')
        self.assertTrue(any("screening" in p for p in d.check_digest_html(bad)))

    def test_tracking_safeguards_in_the_check(self):
        good = d.build_digest_html()
        for bad, word in (
            (good.replace("</body>", '<img src="https://x.example/p.gif"></body>'), "image tag"),
            (good.replace("</body>", '<a href="https://fincrimeradar.org/a?utm_source=x">a</a></body>'), "utm_"),
            (good.replace("</body>", '<a href="https://tracker.example/x">a</a></body>'), "outside"),
        ):
            self.assertTrue(any(word in p for p in d.check_digest_html(bad)), word)
        self.assertNotIn("<img", good.lower())

    def test_send_campaign_refuses_a_bad_digest_before_any_network_call(self):
        env = {"BREVO_API_KEY": "k", "BREVO_LIST_ID": "1", "BREVO_SENDER_EMAIL": "a@b.co"}
        with mock.patch.dict(os.environ, env), mock.patch.object(d.requests, "post", no_network):
            with self.assertRaises(SystemExit) as cm:
                d.send_campaign("s", "<p>no unsubscribe</p>")
        self.assertIn("pre-send check", str(cm.exception))

    def test_dry_run_needs_no_credentials_and_sends_nothing(self):
        with mock.patch.dict(os.environ, {"DIGEST_DRY_RUN": "1"}, clear=False), mock.patch.object(d.requests, "post", no_network), \
                mock.patch.object(d.requests, "get", no_network, create=True):
            for k in ("BREVO_API_KEY", "BREVO_LIST_ID", "BREVO_SENDER_EMAIL"):
                os.environ.pop(k, None)
            d.main()

    def test_a_good_digest_reaches_send_only_through_brevo_endpoints(self):
        env = {"BREVO_API_KEY": "k", "BREVO_LIST_ID": "1", "BREVO_SENDER_EMAIL": "a@b.co"}
        seen = []

        class R:
            status_code = 201
            text = "{}"
            def json(self):
                return {"id": 5}

        def fake_post(url, **kw):
            seen.append(url)
            return R()

        with mock.patch.dict(os.environ, env), mock.patch.object(d.requests, "post", fake_post):
            d.send_campaign("s", d.build_digest_html())
        self.assertEqual(seen, ["https://api.brevo.com/v3/emailCampaigns", "https://api.brevo.com/v3/emailCampaigns/5/sendNow"])


if __name__ == "__main__":
    unittest.main()
