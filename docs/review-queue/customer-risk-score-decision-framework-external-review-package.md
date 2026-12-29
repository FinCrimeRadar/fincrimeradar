# Customer Risk Scores: What the Number Cannot Decide, external regulatory review package

Status: **PREPARED, NOT REVIEWED. No review outcome exists and none is recorded here.** The outcome section at the end is deliberately blank. Only the founder records a reviewer name, date and verdict, after a human has run the review outside Claude Code (CLAUDE.md sections 7 and 15).

Page: `customer-risk-score-decision-framework.html`. Prepared on 29 December 2026 against `main` at `ca9376998ead2614122b389f86d20dc62c02a0b8`.

## 1. What this package adds to the existing brief

The existing brief, `customer-risk-score-decision-framework-external-review-brief.md` (evidence date 24 October 2026), already holds the claim tables A to E, the limits to challenge and the requested output. Use it as the checklist. This package adds:

1. Page state check. The page text has not changed since the brief was written: a text comparison of the page at the shipping commit `e61f08f` and at this commit shows five changed lines, all navigation labels or a related-reading card pointing to the Control Testing framework. No claim, scenario or grade changed.
2. Things that may have moved since 24 October 2026 and need a fresh look, listed in section 3.
3. The ledger mapping in section 4 (35 entries, all `verified`, none retained-as-estimate, none removed), so each brief row can be traced to a claim ID.
4. A paste-ready reviewer prompt in section 5 and a blank outcome form in section 6.

## 2. Scope the reviewer must cover

1. Statutory scope and trigger claims, rows A1 to A12 of the brief (MLR 2017 regulations 18, 28 and 33). Highest risk.
2. What the FCA material establishes, rows B1 to B10 (FCA risk assessment findings of 11 November 2025, the Money Laundering Through the Markets review of January 2025, FCG 1.1, 2.2.4 and 3.2.3).
3. FinCrimeRadar assessments that must not read as source statements, section C of the brief.
4. Scenario and quiz grading, section D (two graded scenarios, five-question knowledge check; grades are fixed in the HTML and checked by `scripts/check_customer_risk_score_framework.py`).
5. Confirmation that the scenario figures are fictional and labelled so (section E).

## 3. Items that may have changed since the 24 October 2026 evidence date

1. Regulation 33(1)(b) and the FATF call for action definition: the page says the wording changed with effect from 30 June 2026 (SI 2026/621 reg 19). Check that no later amending instrument touches regulations 18, 28 or 33. For context only: the FATF call for action list published on 30 October 2026 names Iran, North Korea and Myanmar, as read in a browser on 29 December 2026; the page does not name jurisdictions.
2. FCA Handbook FCG 1.1, 2.2.4 and 3.2.3: reread the live Handbook pages for status or wording changes after October.
3. HM Treasury MLR reform: confirm nothing has been laid that changes the regulation 28 customer risk assessment factors.
4. The brief says the statutory and FCA pages were read through a web-fetch helper, not a browser. The reviewer's own direct read is the independent check; do not rely on the source pack's retrieval notes.

## 4. Ledger mapping (all entries `customer-risk-score-decision-framework.` plus the suffix, status verified)

| Brief rows | Claim ID suffixes |
| --- | --- |
| A1, A2 | `reg18-28-33-no-prescribed-model.001`, `reg18-1-business-risk-assessment.001`, `reg18-2-3-factors-size-nature.001` |
| A3, A4, A5, A6 | `reg28-12-extent-reflects-risk-assessment.001`, `reg28-13-case-risk-factors.001`, `reg28-16-demonstrate-appropriate.001`, `reg28-11-ongoing-monitoring.001` |
| A7 | `reg18-4-record.001` |
| A8 to A12 | `reg33-1-fact-based-and-assessment-based-cases.001`, `reg33-1b-call-for-action-and-exception.001`, `reg33-1b-wording-changed-30-june-2026.001`, `reg33-7-risk-factors-not-always-high.001` |
| B1, B10 | `find-status-existing-requirements.001`, `find-cra-coverage-and-generic-wording.001` |
| B2, B8 | `fcg-1-1-status.001`, `fcg-regular-review-wording.001` |
| B3, B9 | `mltm-cs17-structure.001`, `mltm-8-1-reg28-12-13.001`, `mltm-8-8-reasonable-approach.001`, `mltm-8-4-8-5-observations.001`, `mltm-8-6-rationale-overrides.001`, `mltm-8-9-good-poor-practices.001`, `mltm-8-3-trigger-events.001`, `mltm-9-9-review-cycles.001` |
| B4, B5, B6 | `find-weightings-subfactors-joined-up.001`, `find-cra-feeds-cdd-tm.001`, `find-cra-mi-senior-committees.001`, `find-document-and-approve-methodology-changes.001`, `find-regular-review-quarterly-or-triggered.001`, `find-poor-limited-testing-on-change.001`, `find-poor-growth-and-rapid-expansion.001`, `find-poor-static-assessment.001` |
| B7 | `fcg-3-2-3-poor-practice-examples.001`, `fcg-3-2-3-good-practice-examples.001` |
| Method | `methodology-statement-source-reading.001` |

The mapping is by subject and is an aid, not a record that any row was independently reviewed.

## 5. Paste-ready reviewer prompt

Use the text between the lines as the prompt for a model that has not seen the drafting session, together with the brief and the page.

---
You are an independent legal and regulatory reviewer. Review the page `customer-risk-score-decision-framework.html` against the checklist in `customer-risk-score-decision-framework-external-review-brief.md`. Open every primary source yourself from the official publisher and do not rely on retrieval notes. For each row in sections A and B return: confirmed, confirmed with edit (give the exact edit), or rejected, with the passage or provision you relied on. For section C return any sentence that reads as a statement by the authority when it is our assessment. For section D say whether each graded option is fairly graded. State anything you could not open or verify. Do not soften findings. End with PASS only if no unresolved material finding remains, otherwise HOLD, and list each unresolved finding. Say clearly which statements you checked against the live source and which you checked only from the page.
---

## 6. Outcome record (blank, to be completed by the founder after a human review)

| Field | Value |
| --- | --- |
| Reviewer and tool | |
| Review date | |
| Head SHA reviewed | |
| Verdict (PASS or HOLD) | |
| Unresolved findings | |
| Corrections required before approval | |

Until this table is completed by the founder, the Customer Risk Score framework has no recorded external review outcome and must not be described as externally reviewed.
