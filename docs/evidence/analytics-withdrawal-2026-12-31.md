# Analytics withdrawal race, 31 December 2026

Release blocker found while verifying the consent behaviour. Present on production: `js/consent.js` there is the same as `main` at `6b65c06`.

## Defect
A visitor who withdrew analytics consent shortly after a page loaded still had that page's `page_view` sent, with the granted consent state (`gcs=G101`). Reproduced on fincrimeradar.org with measurement hits blocked: withdrawal 2 seconds after load, request started 2.3 seconds after the click; withdrawal 8 seconds after load, nothing.

## Root cause
For a visitor who already holds a GA cookie, `gtag.js` builds the `page_view` at load and keeps it in its own queue for about five seconds. It does not check consent or `ga-disable` again when it sends. A first ever acceptance sends within a few hundred milliseconds, so it does not show the delay.

- Initiated before the withdrawal: a page view already sent. It cannot be recalled, and withdrawal does not apply to it retrospectively.
- Initiated after the withdrawal: the queued page view. This is the defect.

The earlier withdrawal evidence only covered pages open longer than the delay, and the stubbed browser tests sent nothing later, so neither could see it.

## Options measured with the real tag (returning visitor, withdrawal 1 second after load, hits blocked)
| Attempt | Queued request after withdrawal |
| --- | --- |
| `ga-disable` only | Sent |
| Consent update to denied only | Sent |
| Both, the previous behaviour | Sent |
| `send_page_view: false` with manual dispatch | Sent |
| `transport_type: 'beacon'` | Sent |
| Reload after withdrawing | Sent |
| Leave the page | Sent as the page unloads (see below) |

The page instrumentation used for this table did not see requests made during unload and first recorded "leave the page" as not sent. Chrome's network log shows otherwise: on production, withdrawing and then leaving started the queued request 0.04 seconds after the click.

`send_page_view: false` only stops the automatic page view. A manually dispatched one goes into the same queue. With nothing dispatched, nothing was sent.

Enhanced Measurement, checked separately: a scroll and a history change joined the queue and were sent together about five seconds after load, including when consent was withdrawn a second after they happened. An outbound click produced no request in this run. Interactions after withdrawal produced none.

## Fix
On withdrawal, a page that had loaded the tag adds a Content-Security-Policy limiting `connect-src` and `img-src` to this site and its API. The browser then refuses the tag's requests, whatever it queues. The policy lasts for that page: a new acceptance takes effect from the next page load. Pages that never loaded the tag are unchanged.

`send_page_view` was not changed, because it does not address the race.

## Before and after with the real tag
`scripts/verify_deployment_consent.py`, measurement hosts unresolvable:

| Target | Result |
| --- | --- |
| fincrimeradar.org, current code | Exit 1. Requests started after withdrawal at every delay, same tab and cross tab, desktop and mobile, and on leaving the page. |
| Candidate served locally | Exit 0, 78 checks. Nothing started after any withdrawal. Requests seen before it at 6 seconds, and in both no-withdrawal controls. |

The production run also fails the checks for the advertising consent off build, which is not deployed.

## Limits
- Covers `fetch`, `XMLHttpRequest`, `sendBeacon`, WebSocket and images. It does not restrict scripts or frames. The deployment check reads Chrome's network log, so a different transport would show there.
- After withdrawal, that page cannot connect to any origin outside the list. A new external dependency must be added to `js/consent.js`.
- A change in Google's tag could alter the behaviour. Rerun `scripts/verify_deployment_consent.py` after any change to consent code.

## Coverage
- `scripts/test_analytics_withdrawal_browser.py`: stand-in tag with a delayed send over four transports; withdrawal at 100ms, 500ms, 1, 2, 4 and 6 seconds in the same and another tab, slow tag, history, later acceptance. It failed 12 checks before the fix.
- `scripts/verify_deployment_consent.py`: real tag, same delays on desktop; any measurement request started after a withdrawal fails the run.
