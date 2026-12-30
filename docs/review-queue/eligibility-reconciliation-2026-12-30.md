# Eligibility reconciliation for the ten approved articles, 30 December 2026

Assessed against `main` `a69d78b` with the eligibility validators unchanged. No eligibility flag is changed, `adsense_eligible` stays false for every page, and nothing is resubmitted to AdSense. "PASS" below means the validator rules pass. It is not a recommendation to enable advertising, and the flag is a separate human decision.

## What was recorded

- `unverified_claim_count = 0` for all ten pages, on the ledger assessment: every entry tied to each page is `verified` (AML guide part 1 also holds three `unverifiable-remove` entries, which record claims already removed), none is `needs-review`, and no entry is overdue. Figures inside labelled composite scenarios are illustrative and not counted. Limit of this assessment: it rests on ledger status and a scan-versus-ledger cross-check, not a fresh reading of every sentence.
- `regulatory_review_status = approved` only for rows 2, 3 and 10, where a documented independent page-level PASS exists and the visible page text is unchanged since the reviewed state (see table). Nothing else was set.

## Reconciliation of existing review outcomes

| Page | Documented outcome | Does it cover current content |
| --- | --- | --- |
| E-commerce fraud system guide | PASS after two source corrections, Codex, 18 Oct 2026 (`e-commerce-fraud-part-1-independent-review.md`) | Yes. Visible text identical to first commit `f544c44` except one navigation label. Dated, and scheme and SCA rules age |
| Financial crime control testing framework | PASS, Codex, 1 Nov 2026 (external review brief), which does not authorise publication | Yes, with one record gap. Visible text identical to first commit `3ee4d77` except a navigation label. The reviewed SHA is not recorded |
| Customer risk score decision framework | PASS, ChatGPT, 30 Dec 2026 on `3460663` (`remediation-2026-12-30-crs-di.md`) | Yes. Only change since is the one clarification the review requested (`4d39c1c`) |
| Failure to prevent fraud essay | Scope PASS on the reviewed corrections of `cad926f`, founder reported, no reviewer name or time | Text and script unchanged since `cad926f`. Scope PASS, not a recorded whole-page verdict |
| Money mule case file | Same scope PASS | Text unchanged since `cad926f`. Same limitation |
| AML guide part 1 | Same scope PASS | Changed after: 10 visible lines since `cad926f` (bounded round `7f9b63c`) |
| Scam compound guide | Same scope PASS | Changed after: 12 visible lines since `cad926f` |
| Information sharing guide | Same scope PASS | Changed after: 28 visible lines since `cad926f` (`7f9b63c`, `8589575`) |
| Gambling white label guide | Same scope PASS | Changed after: 20 visible lines since `cad926f` (`7f9b63c`, `8589575`) |
| The Invisible Bank guide | PASS on head `0951cba`, 20 Dec 2026 | Substantive text unchanged since `0951cba` (later commits: consent script, a navigation label, CSS sizes, publication date metadata) |

## The Invisible Bank dates, reconciled without backdating

The review is dated 2026-12-20. Publication is 2026-12-21 (`3908828` set it, Europe/London, merge at 00:02 on 21 Dec). Both dates are true and were left as they are. The validator requires a review dated on or after publication and not before the last modification (2026-12-21). A pre-publication review therefore cannot satisfy it, and no date was altered to make it do so. The gap closes only with a genuine confirmation dated on or after 21 December 2026, for example a post-publication reading by the founder or the independent reviewer of the current page.

## Ten-page result

| # | Page | Validator result | Remaining gap |
| --- | --- | --- | --- |
| 1 | The Invisible Bank | HOLD | `date_reviewed` precedes publication and the 21 Dec modification. Needs a genuine post-publication review confirmation |
| 2 | E-commerce fraud system guide | PASS | None under the validators |
| 3 | Financial crime control testing framework | PASS | None under the validators. Record gap: reviewed SHA not recorded |
| 4 | Failure to prevent fraud essay | HOLD | Regulatory review not approved. Needs a page-level verdict on `cad926f`, which is identical to current text |
| 5 | Money mule case file | HOLD | Same. Text identical to `cad926f` |
| 6 | AML guide part 1 | HOLD | Regulatory review not approved. Needs review of the bounded delta since `cad926f` |
| 7 | Scam compound guide | HOLD | Same, 12 lines |
| 8 | Information sharing guide | HOLD | Same, 28 lines |
| 9 | Gambling white label guide | HOLD | Same, 20 lines |
| 10 | Customer risk score framework | PASS | None under the validators |

## Remaining regulatory review gaps requiring independent assessment

1. Rows 4 and 5: a recorded page-level verdict from the reviewer who ran the `cad926f` review. No new review is needed, only the verdict, because the text has not changed.
2. Rows 6 to 9: review of the delta since `cad926f` only (AML part 1 and with it AML part 2 and PEP part 1 which carry the same corrections; scam; information sharing; gambling). A full re-review is not required.
3. Row 1: a post-publication confirmation.

## Genuine blockers versus technical debt

- Genuine blockers (validator gates): the six `regulatory_review` holds above and the Invisible Bank date gate.
- Not validator gates, but open: catalogue-wide contrast and target size debt (BACKLOG, PR 65 residuals), axe-core not run, Search Console sitemap and `ads.txt` authorisation status, open ledger items on other pages, and the BACKLOG rule that the selected indexable catalogue must be repaired before any resubmission.
- Technical debt only: record keeping gaps (reviewer names and times not supplied for the `cad926f` review, control testing reviewed SHA not recorded).
