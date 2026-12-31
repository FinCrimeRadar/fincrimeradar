# Google CMP, ads.txt and indexing investigation, 31 December 2026

External review of this investigation at `5e00252`, reported by the founder on 31 December 2026: CONDITIONAL PASS; the refinements are applied here. A second scoped review at `bdf4e4b`, also CONDITIONAL PASS, passed the regulation 40 wording and the timed withdrawal evidence and held the live experiment pending stronger isolation.

Verdict: **HOLD**. No advertising code added, no consent control changed, nothing deployed, no AdSense resubmission.

## 1. Google consent message

### Confirmed

1. Production pages load `fundingchoicesmessages.google.com/i/pub-1158691611711023?ers=1` unconditionally. The loader `fcr-ads.js` is not deployed.
2. In a fresh headless Chrome profile on production, Google's tool reports `cmpStatus: loaded`, `cmpId 300`, `gdprApplies: true`, `displayStatus: hidden`, with an empty TC string.
3. No message renders, including with Google's preview parameter `?fc=alwaysshow&fctype=gdpr`. The script served for this publisher holds the toolbar and "Privacy and cookie settings" strings; decoding it found no consent dialog text.
4. The footer link "Privacy and cookie settings" is shown, and clicking it sends Google requests but opens nothing. This reproduces the reported defect.
5. No page carries the AdSense code (removed in PR #42).
6. Google documents the AdSense code as a prerequisite for previewing a published message ([10924669](https://support.google.com/adsense/answer/10924669)): the message must be published to the site and "the AdSense code needs to be located on the page". The troubleshooting page ([14660912](https://support.google.com/adsense/answer/14660912)) lists tagging the page with the AdSense tag first, and mentions a separate Privacy & messaging tag only for publishers using ad blocking recovery.
7. By code reading, `scripts/ad_activation/fcr-ads.js` requests `adsbygoogle.js` only after the TCF API reports consent. If the message needs that tag, activation as written would deadlock: no tag, so no message, so no consent, so no tag.

Item 7 is a latent design dependency. It is **not** why the dashboard shows zero messages today, because the loader is not on any page. Today there is simply no AdSense tag at all.

### Dashboard findings (verified by the founder, 31 December 2026)

- The European regulations message is **published** for fincrimeradar.org.
- The Auto ads dashboard contains **no site rows**, so Auto ads cannot be confirmed as disabled.

Claude Code has no console access and has not seen these screens.

### Hypothesis, not yet proven

The missing AdSense tag is the whole reason no message is served. Not excluded:

- the AdSense site status (not approved or not ready) stops delivery. The Google pages read state no such rule, and do not rule it out;
- whether the empty Auto ads site list means the site is not set up as expected in AdSense;
- the `?ers=1` snippet now on the pages is the ad blocking recovery tag rather than a general message tag. No Google page read names the snippet. Compare it with the console's Privacy & messaging tagging screen.

### Ruled out

Content Security Policy (no header), Referrer Policy (none set, so the browser default applies, which Google says is sufficient), region (`gdprApplies: true` in the test), homepage suppression (the privacy URL is `/privacy.html`), a second TCF CMP (the FinCrimeRadar banner is analytics only).

## Outcome: investigation closed, deferred until advertising activation

Founder decision, 31 December 2026, following a scoped PASS for the diagnostic work at `c791ad9`: the live CMP investigation is closed and deferred until advertising activation. The experiment has not been run and must not be run under this decision. The script and its limitations below are preserved for that later work.

## 2. Isolated tag experiment (prepared, not run, not authorised)

`scripts/experiment_cmp_tag.py` injects the AdSense tag into the live page inside a throwaway headless browser. Nothing is deployed. The live mode does **one render test**: one visit with `?fc=alwaysshow&fctype=gdpr`, a screenshot, and no clicks. Consent, rejection and option tests are deliberately not in the script.

Neither network layer is sufficient alone, and the set has not been shown to be complete.

| Safeguard | Demonstrated offline | Not covered or not demonstrated |
| --- | --- | --- |
| Chrome sandbox and site isolation left on | No flag disables either; the cross-site frame ran as its own target | The sandbox itself is not probed |
| DevTools endpoint ownership: port 0, read from the new profile, browser process id matched | Match on every run | The mismatch branch has not been exercised |
| Request interception, default deny, browser session and every attached target | Requests from the page, a cross-site frame, a dedicated worker, a shared worker and a service worker were all seen and refused | WebSocket and WebRTC are not intercepted; other target types not tried |
| Abort on a request to a Google advertising host | The browser process was killed while the request was still paused | Only a document navigation was used to trigger it |
| Abort on an ad slot | Triggered in the top page | Frames not tried; closed shadow roots are not observed |
| Name resolution limited to three hosts | With interception off, four ad hosts did not resolve | Cannot restrict paths on pagead2.googlesyndication.com, which serves both scripts and ad requests |
| `pauseAdRequests` pinned | Held through two reset attempts in the top page | Not applied inside frames |

The self-test passed three times running; no Google ad tag was loaded. `python scripts/experiment_cmp_tag.py --selftest` repeats it.

Because the abort covers every advertising host, a harmless telemetry ping from Google's script would also end the run. That would be recorded as aborted, and loosening it needs a fresh decision.

Before any live run: founder authorisation (the script refuses without `--authorised-by`). Auto ads cannot be confirmed off. Residual risk: Google sees its tag load from an automated browser under the publisher id, and an ad request sent through an allowed script path would not be caught; none is known.

## Funding Choices

Proposal to switch it off while no page carries advertising: `funding-choices-removal-proposal.md`, with the exact patch. Not applied.

## 3. Consent verification matrix

Real tests: `scripts/probe_production_consent.py`, output in `consent-matrix-production-2026-12-31.json`. Production site, real Google CMP, one test machine, headless Chrome. GA collection was blocked in the browser; attempted requests are still logged. Mocked tests: `scripts/test_cookie_consent_browser.py`, 261 checks passed, 0 failed, stub CMP.

| Case | Real Google CMP or production | Result |
| --- | --- | --- |
| First visit, no stored consent (1280 and 390) | Production | Only Funding Choices requested. No analytics, no ad request, no ad tag. Analytics banner shown, no horizontal overflow |
| Google consent, rejection, granular choices | Production | **Not testable**: no message is served. Mocked passes do not stand in for this |
| Google choice persistence, withdrawal, cross-tab | Production | **Not testable**, same reason |
| Analytics reject, accept, persistence across navigation | Production | As designed |
| Analytics withdrawal via Analytics preferences, two tabs | Production, two timed passes | Both tabs `rejected`. Every GA request was a `page_view` initiated 1.6 to 25 seconds **before** the withdrawal click; none was initiated afterwards during about 50 seconds that included a further event and a navigation. See `withdrawalTiming` in the JSON |
| localStorage blocked | Production | Banner shown; rejection holds across reload through the fallback cookie |
| Third party cookies restricted | Production | Same as first visit |
| Google CMP blocked | Production, browser-level block | Analytics banner still appears, footer Google link stays hidden, no analytics or ad request |
| CMP slow, silent, stub or throwing | Mocked only | Pass in the mocked suite |
| Regions outside this test's, other browsers, real phones | Not run | Unverified |

The `withdrawalTiming` times are the browser's own request initiation times, so they do not depend on when the test read the event. The first run at `5e00252` showed one GA request per tab in two withdrawal steps because it grouped requests by read time. GA hits were blocked in the browser (`blockedInBrowser: inspector`), so GA received none of them.

### The FCCDCF cookie

Measured on production in clean profiles (`consentToolCookies` in the JSON):

| Attribute | Observed |
| --- | --- |
| Set | On the first page view, before any choice. Not set when Funding Choices is blocked |
| Domain and path | `.fincrimeradar.org`, `/` |
| Lifetime | 390 days, persistent |
| Flags | Not `Secure`, not `HttpOnly`, no `SameSite` attribute set |
| Value | An identifier in UUID format, different in each of the clean profiles tested, and a timestamp |
| Analytics reject | Cookie stays |

**Purpose: not established.** The Google pages read (cookie policy, AdSense and Ad Manager help, Funding Choices API reference) do not name FCCDCF or FCNEC. Third party cookie databases disagree on its category and are not relied on. It is therefore not classified as strictly necessary. The privacy policy now states the observed facts.

**Open for the founder:** an identifier stored before consent may need consent under UK PECR unless an exemption applies. That is a legal question this investigation does not answer.

## 4. ads.txt and crawler access

| Check | Result |
| --- | --- |
| `https://fincrimeradar.org/ads.txt` | 200, `text/plain; charset=utf-8`, `google.com, pub-1158691611711023, DIRECT, f08c47fec0942fa0` |
| `http://fincrimeradar.org/ads.txt` | 308 to the HTTPS URL |
| `www` over HTTP and HTTPS | 308 redirects ending at the apex file |
| `robots.txt` | 200, `Allow: /` |
| Mediapartners-Google, Googlebot and Google-adstxt user agents | 200. These were user agent strings sent from our machine, not Google's crawlers |

No change made to `ads.txt`. The AdSense "Not found" status cannot be diagnosed from the server side; recheck it in the console.

## 5. Indexing: gambling, AI agent and stablecoin freezing guides

Search Console URL Inspection, supplied by the founder on 31 December 2026:

| Guide | Coverage | Last crawl | Fetch and indexing | Canonical |
| --- | --- | --- | --- | --- |
| Gambling white label | Crawled, not indexed | 13 August 2026 | Successful, indexing allowed | Correct selected canonical |
| AI agent transaction | Crawled, not indexed | 12 August 2026 | Successful, indexing allowed | Correct selected canonical |
| Freezing a stablecoin | URL unknown to Google | None | No data | No data |

Checked from our side: all three return 200, are in the sitemap, carry a self-referencing canonical, have no robots meta or `X-Robots-Tag`, and have internal links. No technical blocker was found.

**Sitemap, supplied by the founder:** successfully read on 30 December 2026, 73 URLs discovered. The sitemap has therefore been processed. Why the freezing guide is still "unknown to Google" is not explained by anything checked here. The two crawled guides were last seen in August and may have changed since; whether that bears on their exclusion is not established. Requesting indexing is the founder's action. The sitemap is unchanged.
