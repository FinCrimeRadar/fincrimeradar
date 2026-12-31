# Google CMP, ads.txt and indexing investigation, 31 December 2026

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

### Hypothesis, not yet proven

The missing AdSense tag is the whole reason no message is served. Not excluded:

- the AdSense site status (not approved or not ready) stops delivery. The Google pages read state no such rule, and do not rule it out;
- the message is published against a different site or property in the console;
- the `?ers=1` snippet now on the pages is the ad blocking recovery tag rather than a general message tag. No Google page read names the snippet. Compare it with the console's Privacy & messaging tagging screen.

### Ruled out

Content Security Policy (no header), Referrer Policy (none set, so the browser default applies, which Google says is sufficient), region (`gdprApplies: true` in the test), homepage suppression (the privacy URL is `/privacy.html`), a second TCF CMP (the FinCrimeRadar banner is analytics only).

## 2. Controlled tag experiment (needs founder approval, not run)

**Stage A, test browser only, nothing deployed.** In a throwaway headless profile, inject into the live page before its own scripts run:

```js
(window.adsbygoogle = window.adsbygoogle || []).pauseAdRequests = 1;
var s = document.createElement('script'); s.async = true; s.crossOrigin = 'anonymous';
s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1158691611711023';
document.documentElement.appendChild(s);
```

Google documents `pauseAdRequests` for holding ad requests while consent is collected ([7670312](https://support.google.com/adsense/answer/7670312)). It does not say the Google message renders while paused, which is what the test establishes.

| Item | Detail |
| --- | --- |
| Precondition | Founder confirms in the console that Auto ads are off and the message is published for fincrimeradar.org |
| Procedure | Visit with and without `?fc=alwaysshow&fctype=gdpr`; record whether the dialog renders; then consent, reject and manage options in separate clean profiles; record TC string, cookies and every request |
| Pass | Dialog renders and no ad request (`/pagead/ads`, `doubleclick.net`) is sent in any path |
| Risks | Google sees its tag load from an automated browser under the publisher id; Google says scripts still load while requests are paused; no visitor is exposed; effect on the AdSense account is not documented |
| Rollback | Close the browser. Nothing persists |

**Stage B, only if Stage A passes, separate decision.** Loading the tag for visitors sends requests to Google before consent. That needs a founder and legal decision, a privacy policy change (it currently says no AdSense code is loaded), a rework of `fcr-ads.js` and new tests. Not proposed for deployment here.

## 3. Consent verification matrix

Real tests: `scripts/probe_production_consent.py`, output in `consent-matrix-production-2026-12-31.json`. Production site, real Google CMP, one test machine, headless Chrome. GA collection was blocked in the browser; attempted requests are still logged. Mocked tests: `scripts/test_cookie_consent_browser.py`, 261 checks passed, 0 failed, stub CMP.

| Case | Real Google CMP or production | Result |
| --- | --- | --- |
| First visit, no stored consent (1280 and 390) | Production | Only Funding Choices requested. No analytics, no ad request, no ad tag. Analytics banner shown, no horizontal overflow |
| Google consent, rejection, granular choices | Production | **Not testable**: no message is served. Mocked passes do not stand in for this |
| Google choice persistence, withdrawal, cross-tab | Production | **Not testable**, same reason |
| Analytics reject, accept, persistence across navigation | Production | As designed |
| Analytics withdrawal via Analytics preferences, and in a second tab | Production | Both tabs `rejected`, GA cookies removed. Steps 7 and 8 of the JSON show one GA request per tab: these were page views from the accepted state read late from the event queue. A separate timed run (two passes) saw no GA request in either tab for 15 s after withdrawal, nor after a further event and navigation |
| localStorage blocked | Production | Banner shown; rejection holds across reload through the fallback cookie |
| Third party cookies restricted | Production | Same as first visit |
| Google CMP blocked | Production, browser-level block | Analytics banner still appears, footer Google link stays hidden, no analytics or ad request |
| CMP slow, silent, stub or throwing | Mocked only | Pass in the mocked suite |
| Regions outside this test's, other browsers, real phones | Not run | Unverified |

Also observed: Funding Choices sets a first-party `FCCDCF` cookie on the first visit, before any choice. The privacy policy describes the request to Google but does not name this cookie.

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

All three return 200, are in the sitemap, carry a self-referencing canonical, have no robots meta or `X-Robots-Tag`, and have internal links from the Knowledge Hub and other guides. No technical cause was found. The extensionless forms return 404, which matters only if Search Console lists those URLs. The exclusion reason, last crawl date and Google-selected canonical are needed from Search Console URL Inspection; this session has no access. The sitemap is unchanged.
