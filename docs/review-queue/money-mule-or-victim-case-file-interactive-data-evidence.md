# Review evidence: Money Mule or Victim case file, interactive scenario data

Prepared 30 December 2026. Companion to `docs/review-queue/money-mule-or-victim-case-file-external-review-package.md`, which is unchanged.

The Case File's decision reasoning, option feedback, evidence rows and source references are held in `js/money-mule-case-file-data.js` and rendered by `js/money-mule-case-file.js`, not in the published HTML alone. A review of the HTML on its own does not see the scenario content the reader actually works through. The reviewer should therefore be given both this file's data listing and the published page text from the package.

Status: **PREPARED, NOT REVIEWED.** No review outcome is recorded here.

## What the data file contains

- The synthetic case facts (Customer R and the recruiter), all fictional.
- The decision stages, options, grades and per option feedback.
- Where sources [2], [6], [7] and [8] (FCA, FCA National Fraud Database review, Cifas, Financial Ombudsman Service) are cited inside decision reasoning.
- The source register (entries 1 to 9, including WCAG 2.2, which is a design target and not a demonstrated compliance claim).

## Instruction to the reviewer

Review `js/money-mule-case-file-data.js` at the head SHA under review, in full, together with the page text in the package. For each cited FCA, Cifas or FOS statement used in decision reasoning, confirm it against the cited source and report PASS, PASS WITH REFINEMENT or FAIL. Confirm that no inference or recommendation is presented as the wording of the source, and that composite facts are labelled fictional.

The file is checked in at `js/money-mule-case-file-data.js` and is the single source of truth. It is deliberately not copied here, so this evidence cannot go stale against the file.
