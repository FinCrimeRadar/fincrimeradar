# Proposal: switch off Google Funding Choices while no page carries advertising

Status: **for review. Not applied, not deployed.** The exact change is `funding-choices-removal.patch` beside this note (`git apply docs/evidence/funding-choices-removal.patch`).

## Why

Every page is advertising ineligible and no message is served, so the tool gives no operational benefit today. It still sends a request to Google on first view and sets `FCCDCF`, whose purpose and legal basis are not established.

## What the patch does

- Removes the Funding Choices script and the `googlefcPresent` snippet from 74 pages.
- Removes the "Privacy and cookie settings" footer link (partial and inline footers), which currently opens nothing.
- Removes the two sentences about Google's message from the analytics banner.
- Rewrites the privacy policy passages to say the tool is switched off and that an existing cookie stays until it expires.

`js/ad-prefs.js` and the CMP waiting code in `js/site-chrome.js` are left in place so the change reverts cleanly.

## Trial results (patch applied to a throwaway checkout, 31 December 2026)

| Check | Result | Needed before merge |
| --- | --- | --- |
| Node tests | 178 pass, 2 fail: both assert the footer link | Update the two assertions |
| Consent browser suite | 250 pass, 11 fail: 7 assert the footer link; 4 cross-tab cases wait 1.5s for a banner that now takes up to 2.5s. With only that wait raised to 3.5s: 254 pass, 7 fail | Update the assertions and the wait |
| Footer browser suite | `tm-guide.html` link assertions fail | Update |
| Investment scam static check | Its allowed script list includes the Funding Choices URL (the check already fails on `main`) | Remove the URL |

The consent suite serves its mock consent tool in place of the Funding Choices script. With the script gone the mock never loads, so scenarios that pass may no longer test what their names say. The suite needs to inject the mock another way before its CMP results are relied on.

## Consequences to weigh

- **Analytics banner delay.** The banner waits up to 2.5 seconds for a consent tool before showing. With none present, every first visit waits that long (2.3 seconds measured with the tool blocked). Shortening the wait is a separate change and is not in the patch.
- **Existing visitors** keep `FCCDCF` until it expires (390 days) or they delete it. The patch does not delete it.
- **Advertising later.** `fcr-ads.js` needs the TCF API, so a consent tool must be restored or replaced before any activation.
- **AdSense review.** `ads.txt` is untouched. Whether removing the tool affects Google's site review is not known.
- **Experiment.** After removal, the tag experiment would test whether the AdSense code alone brings the message, a slightly different question.

## Recommendation

Apply it, after the test updates, in its own PR. Keeping the tool only helps if the message experiment is wanted first.
