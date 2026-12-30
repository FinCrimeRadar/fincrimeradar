# Founder final decision sheet: ten article tranche

Prepared 30 December 2026 against main `a9951a8` (the state after PR #74). It supersedes the reading sheet `docs/FOUNDER_APPROVAL_TRANCHE_1.md` as the working document and does not replace its definitions.

## What this sheet does and does not do

- **Independent regulatory review** means a review run outside the Claude Code session by a separate reviewer against the published page. **Founder editorial approval** is your own decision. They are different columns and one does not imply the other.
- Nothing here is a founder approval, and no approval is recorded by this change. Only `/the-invisible-bank-guide.html` carries a recorded approval (2026-12-20, preserved and untouched).
- No review outcome below was produced by Claude Code. Claude cannot run an independent review of its own work, and no reviewer name, outcome or date has been invented. Where no outcome exists the sheet says so.
- All pages remain advertising-ineligible. Screening stays paused. AdSense resubmission stays on HOLD.

## The six review gaps (pages 4 to 9) are prepared, not closed

A gap is closed only when an independent reviewer returns a verdict. That cannot be done inside this session, so six ready-to-run review packages are provided, one per page, in `docs/review-queue/<slug>-external-review-package.md`. Each holds a paste-ready reviewer prompt, every ledger claim with its source, the full published page text and a blank outcome table. All six can be run as one batch. Until the outcome tables are completed, pages 4 to 9 have no page-level independent review on record.

## Decision table

| # | Page | Independent review on record | Outstanding concerns | Recommended decision |
| --- | --- | --- | --- | --- |
| 1 | The Invisible Bank guide | Page level PASS, PR 54 head `0951cba`, 2026-12-20 | None | Already approved (2026-12-20). No action |
| 2 | E-commerce fraud system guide | Page level PASS after two source corrections, Codex, 18 October 2026 | Scheme and SCA rules age; the PASS is dated | Eligible for your approval after you read it. Reasonable to approve |
| 3 | Financial crime control testing framework | Page level PASS, Codex, 1 November 2026 (states it does not authorise publication) | Three entries cite sources read in the implementation session; the review records that it reopened all nine primary sources | Eligible for your approval after you read it. Reasonable to approve |
| 4 | Failure to prevent fraud evidence essay | None page level. Ledger notes mention an earlier external remediation with no result line | Evidence-limitation paragraph updated 29 December 2026 for the SFO Evri investigation. Source [9] added after the last review | Do not approve yet. Run the package, with attention to the SFO paragraph |
| 5 | Money mule or victim case file | Claim level only, ChatGPT 11 September 2026 (seven PASS, one PASS WITH PRECISION REFINEMENT). No page verdict | Experimental Case File format named on the Methodology page; composite scenario labelling | Do not approve yet. Run the package |
| 6 | AML guide part 1 | None page level. Ledger notes mention an external adversarial review that caught earlier errors, no date or result | Time-sensitive reform statements; dated 2023/24 SAR total of 872,048 (NCA has published 2025/26); three ledger entries record original claims that were removed | Do not approve yet. Run the package and decide whether to refresh the SAR figure first |
| 7 | Scam compound money laundering guide | None page level. A ledger note records a two round Codex review with four corrections and no final verdict | Long page with composite scenarios, each must be labelled illustrative; sanctions designations age quickly | Do not approve yet. Run the package |
| 8 | Financial crime information sharing guide | None | Two ICO pages marked under review; gateway wording | Do not approve. Run the package first |
| 9 | Gambling white label blind spot guide | None | Each named UKGC investigation must match its notice | Do not approve. Run the package first |
| 10 | Customer risk score decision framework | Page level PASS, ChatGPT, 30 December 2026, on PR #74 head `3460663`, after an earlier HOLD the same day on `a8c01f4`. One clarification requested with the PASS was applied afterwards (`docs/review-queue/remediation-2026-12-30-crs-di.md`) | The PASS covers the reviewed SHA plus that one sentence. Two scenarios and five quiz answers are FinCrimeRadar assessment, labelled as such | Eligible for your approval after you read it. Reasonable to approve |

Tranche 2 (not in these ten): the Digital Identity CDD brief has a page level PASS from the same 30 December remediation review, after the earlier HOLD.

## Corrections applied to rows 4 to 9 on 30 December 2026

Before any of the six packages is run, regulatory corrections were applied to all six pages in one change (record: `docs/review-queue/remediation-2026-12-30-tranche.md`). They are Claude Code's own corrections and have **not** been independently reviewed. The six packages are unchanged and embed the earlier page text, so run the batch review against the corrected pages at the merge SHA. Rows 4 to 9 stay at "do not approve yet". Row 5 now also needs the interactive data file reviewed (`docs/review-queue/money-mule-or-victim-case-file-interactive-data-evidence.md`).

## What the table means in practice

- Four pages are in a position where approval is a reasonable decision once you have read them: rows 2, 3 and 10 (independent PASS on record), with row 1 already done.
- Six pages (rows 4 to 9) should not be approved until their packages are run. The earliest-cheapest order is 8 and 9 first (no review of any kind on record), then 4 to 7.
- Approving anything else is your call. This sheet recommends and does not decide.

## Concerns that apply across the tranche

- The Swift roadmap and FATF consolidated text behind the FATF Recommendation 16 brief rest on an external reviewer's reading. That brief is not in this tranche.
- Three pages cite the dated 2023/24 SAR total of 872,048 (AML guide part 1, SAR guide parts 1 and 3). The NCA has published 2025/26 figures.
- Ten articles remain under the three authoritative source gate. This change adds no citations to close them.

## Decision record (blank, completed only by the founder)

| # | Page | Founder decision | Date | Consent recorded in manifest |
| --- | --- | --- | --- | --- |
| 2 | /e-commerce-fraud-system-guide.html | | | |
| 3 | /financial-crime-control-testing-framework.html | | | |
| 4 | /failure-to-prevent-fraud-evidence-essay.html | | | |
| 5 | /money-mule-or-victim-case-file.html | | | |
| 6 | /aml-guide-part1.html | | | |
| 7 | /scam-compound-money-laundering-guide.html | | | |
| 8 | /financial-crime-information-sharing-guide.html | | | |
| 9 | /gambling-white-label-blind-spot-guide.html | | | |
| 10 | /customer-risk-score-decision-framework.html | | | |

Recording an approval later means setting the page's `approved_by` fields in the content manifest in a separate, explicit step. Approval does not by itself make a page advertising-eligible.

### Final bounded correction round

The founder reported an independent review of PR 76 head cad926f: PASS for the essay and the money mule case file, bounded corrections for the other pages. Those corrections are applied in the same PR (see `docs/review-queue/remediation-2026-12-30-tranche.md`). Reviewer name and time were not supplied and are not recorded. This sheet still records no approvals.
