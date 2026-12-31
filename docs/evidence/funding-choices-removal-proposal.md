# Google Funding Choices switched off while no page carries advertising

Status: **implemented in this branch, not merged, not deployed.** Founder direction of 31 December 2026.

## What changes

- No page loads Funding Choices or signals `googlefcPresent`.
- `js/site-chrome.js` declares `ADS_CONSENT_ENABLED = false`: the analytics banner shows at DOM ready, with no CMP wait. The CMP waiting and watching code is kept.
- While disabled, the same script expires `FCCDCF` by overwriting it, for the host and for `.fincrimeradar.org`. The cleanup code does not read the cookie, or deliberately transmit or log its value. A browser may still attach an existing copy to requests made before the code runs, including the page request itself. The daily digest archive does not carry the script.
- The footer "Privacy and cookie settings" link and `js/ad-prefs.js` are removed. "Analytics preferences" stays.
- The privacy policy says the tool is off, describes the observed cookie (about 13 months, an identifier in UUID format) without stating a purpose, and says how it is expired.

`ads.txt`, AdSense eligibility (false everywhere), Search Console and the verification ledger are unchanged.

## Verification

`scripts/test_ad_consent_off_browser.py` serves the site as `https://fincrimeradar.org` from local files, at 1280px and 390px: no request to the consent tool or an advertising host on any page, no `FCCDCF` created, a seeded one expired while other cookies remain, and analytics acceptance and withdrawal across two tabs. It does not contact production, so production behaviour still needs a check after deployment.

`scripts/test_cookie_consent_browser.py` runs twice: as shipped, and as an activation build (switch set to true and the tag restored in the served files) where the mock consent tools load.

## Before advertising can be activated

1. Restore a consent tool tag on the pages and set `ADS_CONSENT_ENABLED = true` in the same change. The tag alone would be wrong: the banner would not wait, and `FCCDCF` would be expired on every page view.
2. Restore a footer control that reopens the consent message (`js/ad-prefs.js` is in git history).
3. Update the privacy policy.
4. Reopen the deferred CMP investigation (`cmp-and-crawl-investigation-2026-12-31.md`). `fcr-ads.js` still needs the TCF API.

Whether removing the tool affects Google's review of the site is not known.
