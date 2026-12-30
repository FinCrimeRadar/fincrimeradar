# External review batch, 30 December 2026

Two pages go to independent ChatGPT or Codex review together. **No outcome exists for either page and none is recorded.** The founder runs the review outside Claude Code (CLAUDE.md sections 7 and 15), then records reviewer, tool, date, head SHA and verdict in the outcome table at the end of each package. Claude Code does not record those fields.

| Page | Package | Ledger entries | Scenarios | Quiz |
| --- | --- | --- | --- | --- |
| /customer-risk-score-decision-framework.html | `customer-risk-score-decision-framework-external-review-package.md` (with the older `...-external-review-brief.md` as the row checklist) | 35, all verified | 2 | 5 questions |
| /digital-identity-cdd-intelligence-brief.html | `digital-identity-cdd-intelligence-brief-external-review-package.md` | 13, all verified | 2 | 5 questions |

Each package contains the exact ledger claim text, the primary sources with links, the scenarios and graded options verbatim, the quiz questions with the answer the page marks correct, a list of things that may have moved since the evidence date, a paste-ready reviewer prompt and a blank outcome table. The claim, scenario and quiz sections are generated from `verification-ledger.json` and the live page HTML, not retyped.

## How to run it

1. Give the reviewer one package and the matching page text (the file in the repository root). Use a model that has not seen the drafting session. Run the two pages as two separate conversations so findings do not blend.
2. Ask the reviewer to open the primary sources itself. Both pages depend on sources that automated fetching in this environment could not always read, so the reviewer's direct read is the independent check.
3. Return findings to Claude Code as exact edits. Claude Code applies them in a correction PR, with the structural match, internal consistency sweep and ledger reconciliation of CLAUDE.md section 8.
4. Record the outcome tables yourself.

## Highest-risk claims to put to the reviewer first

- Customer Risk Score: regulation 33(1)(b), the FATF call for action definition and the 30 June 2026 wording change (SI 2026/621); regulation 28 factors; FCA findings versus FinCrimeRadar assessment.
- Digital Identity: the boundary between individual identity verification and regulation 28 as a whole; directors, representatives and beneficial owners as separate subjects; the legal weight of the February 2026 approved guidance (regulation 76); inferences from a service's certified role to attribute outputs.
