# Founder approval tranche 1: ten pages for your reading

Prepared by Claude Code on 30 December 2026 from `main` at `9c1f4ec5114304b4d430203094e323bf154a7668`. **Nothing here is an approval, a review outcome or a review date.** Every page stays advertising-ineligible and AdSense resubmission stays on HOLD. The founder columns are blank on purpose. Per-page evidence detail is in `docs/ADSENSE_FOUNDER_REVIEW_PACK.md`.

## Two different things, kept apart

| | Independent regulatory review | Founder editorial approval |
| --- | --- | --- |
| Who | A reviewer outside the drafting session, ChatGPT or Codex run by the founder (CLAUDE.md sections 7 and 15) | The founder, as the named editor |
| What it tests | Whether the law, regulator material and scenario grading say what the page says they say | Whether the page is accurate in your judgement, fit to carry your name, and written to the human standard in CLAUDE.md section 12 |
| What it produces | A verdict (PASS or HOLD) and corrections, recorded with reviewer, tool, date and head SHA | A named approval and date in `data/content_manifest.json` (`approved_by`, `date_reviewed`, `review_evidence`) |
| Does it enable ads | No | No. `adsense_eligible` stays false until you separately decide to enable it |

A claim-level `verified` status in the ledger is Claude's own sourcing record. It is neither of the two columns above. Queue-gate decisions (for example a Codex PASS in a source pack that lets a topic proceed to drafting) are not independent reviews of a published page and are not counted below.

Update, 30 December 2026: the working document is now `docs/FOUNDER_FINAL_DECISION_SHEET.md`. Review packages for rows 4 to 9 are in `docs/review-queue/`; outcomes are blank.

## Reading sheet

Order is suggested reading order, easiest first. "Recorded independent review" lists only what exists in the repository. "Recorded founder approval" is blank except where the manifest already holds one.

| # | Page | Words | Recorded independent review | Recorded founder approval | Before you approve |
| --- | --- | --- | --- | --- | --- |
| 1 | /the-invisible-bank-guide.html | 7279 | Page level: external AI-assisted review PASS on reviewed head 0951cba (PR 54), 2026-12-20 | Existing editorial and regulatory approval, 2026-12-20 (manifest). Preserved, untouched | Nothing. No action needed |
| 2 | /e-commerce-fraud-system-guide.html | 5836 | Page level: independent Codex review, 18 October 2026, PASS after two source corrections (`docs/review-queue/e-commerce-fraud-part-1-independent-review.md`) | None | Read. Scheme and SCA rules can age; the PASS is dated |
| 3 | /financial-crime-control-testing-framework.html | 9137 | Page level: independent Codex review, 1 November 2026, final verdict PASS (brief section 7; it says it does not authorise publication) | None | Read. Three entries cite sources read in the implementation session; the recorded review says it reopened all nine primary sources from their publishers |
| 4 | /failure-to-prevent-fraud-evidence-essay.html | 5763 | Partial: ledger notes refer to an external review remediation, no result line found | None | Read the evidence-limitation note (SFO Evri investigation added 29 December 2026). Consider an independent review of that paragraph |
| 5 | /money-mule-or-victim-case-file.html | 2016 | Claim level in ledger notes: ChatGPT 2026-09-11, seven PASS and one PASS WITH PRECISION REFINEMENT. No page-level summary | None | Read. Case File is an experimental format on the Methodology page |
| 6 | /aml-guide-part1.html | 4607 | Partial: ledger notes say an external adversarial review caught two earlier errors, no date or result line | None | Recheck time-sensitive reform statements at reading time |
| 7 | /scam-compound-money-laundering-guide.html | 7462 | Recorded in a ledger note: two-round Codex review with four material corrections; no final verdict line | None | Long page with composite scenarios; confirm each is labelled illustrative. Designations age quickly |
| 8 | /financial-crime-information-sharing-guide.html | 9494 | Not recorded | None | Recheck the two ICO pages marked under review; confirm gateway wording |
| 9 | /gambling-white-label-blind-spot-guide.html | 4621 | Not recorded | None | Confirm each named UKGC investigation against its notice |
| 10 | /customer-risk-score-decision-framework.html | 10637 | **Independent regulatory review: PASS.** ChatGPT (reported by the founder), 30 December 2026, on PR #74 head `3460663`, after an earlier HOLD the same day on `a8c01f4` that is preserved. Corrections CR01 to CR08 applied, plus one clarification requested with the PASS (`docs/review-queue/remediation-2026-12-30-crs-di.md`). Package: `docs/review-queue/customer-risk-score-decision-framework-external-review-package.md` | None | Hold approval until the independent review exists |

Counts: three pages (rows 1 to 3) have a page-level independent review on record; four (rows 4 to 7) have only claim-level or partial notes; three (rows 8 to 10) have none recorded. Only row 1 has a founder approval.

## Where the digital identity brief sits

`/digital-identity-cdd-intelligence-brief.html` is in tranche 2, not this tranche. An independent ChatGPT review dated 30 December 2026 (reported by the founder) held it pending bounded corrections, DI01 to DI06, and a remediation review of the same date on PR #74 head `3460663` returned PASS, as reported by the founder (`docs/review-queue/remediation-2026-12-30-crs-di.md`). That is independent regulatory review, not founder editorial approval. Its package is prepared in the same review batch as the Customer Risk Score framework (`docs/review-queue/external-review-batch-2026-12-30.md`). Its source pack contains a Codex queue-gate PASS of 6 October 2026, which approved drafting, not the published page.

## What you decide, per page (blank)

| Page | Founder decision (approve, hold, repair) | Consent to record approval, approver name and date | Notes |
| --- | --- | --- | --- |
| /the-invisible-bank-guide.html | (existing approval stands) | n/a | |
| /e-commerce-fraud-system-guide.html | | | |
| /financial-crime-control-testing-framework.html | | | |
| /failure-to-prevent-fraud-evidence-essay.html | | | |
| /money-mule-or-victim-case-file.html | | | |
| /aml-guide-part1.html | | | |
| /scam-compound-money-laundering-guide.html | | | |
| /financial-crime-information-sharing-guide.html | | | |
| /gambling-white-label-blind-spot-guide.html | | | |
| /customer-risk-score-decision-framework.html | | | |

## What recording an approval would change

For each page you approve, with your explicit consent and the date and name you give: `editorial_review_status` and `regulatory_review_status` in `data/content_manifest.json`, `approved_by`, `date_reviewed`, `review_evidence` and `unverified_claim_count`. The validator then lists any remaining blocker. A page approved before a later content change needs a new review (the manifest rule fails a page modified after its review date). `adsense_eligible` is not changed by any of this.
