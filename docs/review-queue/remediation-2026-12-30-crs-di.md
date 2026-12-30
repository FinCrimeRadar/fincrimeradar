# Remediation record: Customer Risk Score framework and Digital Identity CDD brief

Date prepared: 30 December 2026. Base: main `a8c01f4`.

Source of the findings: an independent review by ChatGPT dated 30 December 2026 against main `a8c01f4`, reported by the founder, with both articles on HOLD pending bounded corrections. No PASS is recorded. The corrections below are applied in this change and have **not yet been independently re-checked**. The review packages for both pages describe main `a8c01f4`, so their claim text sections are superseded where this record says so.

Primary sources re-read on 30 December 2026: FCG 3.2.3 (FCA Handbook, read in a browser), regulations 28, 30, 31, 33 and 76 of the Money Laundering Regulations 2017 (legislation.gov.uk, up to date to 29 December 2026), SI 2026/621 regulation 1(4) and regulation 20 (made 9 June 2026), and the OfDIA post of 20 August 2026 (read in a browser).

## Customer Risk Score Decision Framework

| Item | Change made | Ledger | Needs re-check by the independent reviewer |
| --- | --- | --- | --- |
| CR01 | The three statements that treated relationship manager proximity as poor practice now say FCG 3.2.3 lists identifying and effectively managing that risk as good practice. Poor practice items are kept to profitability influence, unevidenced overrides and unevidenced ratings. | `fcg-3-2-3-poor-practice-examples.001` and `fcg-3-2-3-good-practice-examples.001` (claim text already correct, notes added) | Whether any other mention remains |
| CR02 | Regulation 33(1)(a) now includes information made available under regulations 17(9) and 47 (supervisory information) and is described as turning on an assessment of risk, not only the firm's own. The PEP limb covers a customer or potential customer. The regulation 34 qualification is retained. | `reg33-1-fact-based-and-assessment-based-cases.001` (claim text revised) | Paragraph structure |
| CR03 | Regulation 33(2) is explained: customer is a branch or majority owned subsidiary undertaking of a third country entity, and all three conditions must be satisfied. The page says they cannot be inferred from a model score alone. Quiz Q2 explanation updated, answer unchanged. | `reg33-1b-call-for-action-and-exception.001` (claim text revised) | Whether condition (c) is correctly described as the firm's own recorded judgement |
| CR04 | Regulation 33(1)(f) specified in the body and in the trigger list. | same as CR02 | Wording of paragraph (f) after SI 2026/621 regulation 19 |
| CR05 | The "three times as risky" assertion is removed. Correlation is presented as a reason to investigate. Only the shared part of an overlap is netted or capped. | none (FinCrimeRadar assessment, already labelled) | Whether the retained "may have counted one fact three times" is acceptable |
| CR06 | Scenario 1: continued onboarding is conditional on interim controls being adequate to satisfy applicable statutory requirements, otherwise onboarding of the segment is paused. Applied in the best answer recommendation, the decision record (mitigants and decision) and the pause option recommendation. Best answer unchanged. | none | Scenario 1 text |
| CR07 | Scenario 2: the best answer recommendation now says not to let overrides stand merely because sampling is underway, and to review immediately possible statutory trigger breaches and known inadequately evidenced downward overrides. The decision record and mitigants updated. Best answer unchanged. | none | Scenario 2 text |
| CR08 | Dated implementation note (30 December 2026): SI 2026/621 regulations 20 and 36(b), including new regulation 34A, are scheduled to commence on 1 February 2027 under regulation 1(4) and are not in force. New source [9]. | new: `si-2026-621-reg-20-36b-commencement.001` | Commencement wording |

All five correct quiz answers and both best scenario answers are unchanged. The page schema `dateModified` and `article:modified_time` are 2026-12-30, with a visible Last updated row. "Last reviewed" stays 24 October 2026.

## Digital Identity CDD Intelligence Brief

| Item | Change made | Ledger | Needs re-check |
| --- | --- | --- | --- |
| DI01 | Ledger claim text now says regulation 28(18)(a) excludes paragraph (10), and regulation 28(10)(c) separately requires representative identity evidence independent of both the representative and the customer. Scenario 2 Source carries the same point. | `reg28-risk-monitoring-electronic-id.004` (claim text revised, ID preserved) | Scope of 28(10) to directors |
| DI02 | The page says the approved February guidance supports identification and verification, not wider CDD, and that certification is not a blanket statutory safe harbour. | `guidance-identity-scope.001` (note) | Wording |
| DI03 | Regulation 76(6) is described as what the designated supervisory authority (the FCA or the Commissioners for HMRC) must consider in deciding whether a relevant requirement was contravened under its civil penalty powers. | `reg76-approved-guidance.006` (claim text revised) | Wording |
| DI04 | Both scenarios: preserving valid identity evidence does not permit the relationship or transaction to proceed where mandatory CDD cannot be completed. Regulations 30 and 31 are cited with their exceptions (30(3), 30(4), 31(2), 31(3), 31(5)). New source [10]. | new: `reg30-31-verification-timing-and-incomplete-cdd.014`; note on `guidance-residual-duties.002` | Whether the exceptions are summarised accurately |
| DI05 | Attributes generated within a GPG 45 compliant identity check may fall within IDSP certification, standalone additional attributes need their own scope assessment, and OfDIA says there is no obligation to source attributes from certified and registered services. The page does not call separate attribute certification universally mandatory. | `ofdia-confidence-attributes.010` (claim text revised) | Wording against the OfDIA post |
| DI06 | The six-field Proof Boundary Record is presented as FinCrimeRadar control design, not a statutory format. The quiz Q5 legend carries the same statement and the control-cycle bullet says "Consider adding". Answers unchanged. | none (FinCrimeRadar assessment) | Whether the quiz legend change is acceptable |

Both best scenario answers and all five correct quiz answers are unchanged. The quiz has no per question explanation text; the scenario Source, Application and Action blocks carry the explanations. The page schema `dateModified` and `article:modified_time` are 2026-12-30. "Last reviewed" stays 6 October 2026, with a Last updated line.

## Superseded or stale wording outside the two pages

- `docs/review-queue/customer-risk-score-decision-framework-external-review-package.md`, the sections quoting the page (including the override pattern scenario source text that treated relationship manager proximity as poor practice), describe main `a8c01f4` and are superseded by this record.
- `docs/review-queue/digital-identity-cdd-source-pack.md` line 47 (regulation 28(18) wording) predates the DI01 correction and is superseded by ledger claim `reg28-risk-monitoring-electronic-id.004`.
- Ledger claim `reg33-1b-wording-changed-30-june-2026.001` was qualified so it no longer contradicts the outstanding regulation 34A insertion.

## Ledger and site totals

1,030 entries: 955 verified, 54 retained as estimates, 21 removed, 0 needing review. Two new entries were added (CRS commencement, DI regulations 30 and 31). All 1,028 earlier claim IDs are preserved. The methodology page counts are updated to match.

## Independent remediation review outcome

Reviewer and tool: ChatGPT, as reported by the founder. Date: 30 December 2026. Commit reviewed: `3460663c540c871f45451d1ea1cbc2c2b4416bf3` (PR #74). Customer Risk Score framework: PASS. Digital Identity CDD brief: PASS. This follows, and does not replace, the HOLD of the same date on main `a8c01f4`, which is preserved above.

One clarification was requested with the Customer Risk Score PASS and applied in the next commit: a low numerical score produces incorrect treatment if it causes mandatory enhanced due diligence to be omitted, and a low score alone does not establish incorrect treatment. The reviewer saw `3460663`, not the commit carrying that clarification, so the PASS applies to the reviewed SHA plus that one sentence.

These are independent regulatory review outcomes. They are not founder editorial approval.

Deferred to the next maintenance batch: the Customer Risk Score 320px legend clip and the stale per-page sitemap assertions.

## Approvals

No founder approval is recorded. Both pages remain advertising-ineligible. No final PASS is recorded for either page.
