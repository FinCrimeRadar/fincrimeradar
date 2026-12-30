# Customer Risk Scores: What the Number Cannot Decide, external regulatory review package

Status: **PREPARED, NOT REVIEWED. No review outcome exists and none is recorded here.** The outcome section at the end is deliberately blank. Only the founder records a reviewer name, date and verdict, after a human has run the review outside Claude Code (CLAUDE.md sections 7 and 15).

Update, 30 December 2026: an independent ChatGPT review of main `a8c01f4` (reported by the founder) held this page pending bounded corrections. The corrections are listed in `docs/review-queue/remediation-2026-12-30-crs-di.md`. The claim, scenario and quiz sections below describe main `a8c01f4` and are superseded where that record says so. No PASS is recorded and the outcome table remains blank.

Page: `customer-risk-score-decision-framework.html`. Prepared on 29 December 2026 against `main` at `ca9376998ead2614122b389f86d20dc62c02a0b8`. Extended on 30 December 2026 against `main` at `9c1f4ec5114304b4d430203094e323bf154a7668` with the exact ledger claims, primary sources, scenarios and quiz answers (sections 6 to 9), so the reviewer does not need the repository. This package belongs to review batch `docs/review-queue/external-review-batch-2026-12-30.md`.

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

## 6. Exact claims as recorded in the ledger (generated from `verification-ledger.json`, not retyped)

Ledger entries for this page: 35. Statuses: {'verified': 35}

| Ledger ID | Status | Claim text as recorded | Primary source | Verified on |
| --- | --- | --- | --- | --- |
| `customer-risk-score-decision-framework.reg18-1-business-risk-assessment.001` | verified | Regulation 18(1) requires a relevant person to take appropriate steps to identify and assess the money laundering and terrorist financing risks to which its business is subject. Regulation 18 is the business-wide risk assessment duty. It is distinct from the customer risk assessment, which enters through regulation 28(12) and (13). | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 18, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/18 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg18-2-3-factors-size-nature.001` | verified | In carrying out the regulation 18 risk assessment a relevant person must take into account information made available by its supervisory authority and risk factors including factors relating to its customers, the countries or geographic areas in which it operates, its products or services, its transactions and its delivery channels (regulation 18(2)), and must take into account the size and nature of its business in deciding what steps are appropriate (regulation 18(3)). | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 18, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/18 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg18-4-record.001` | verified | Regulation 18(4) requires a relevant person to keep an up-to-date record in writing of all the steps it has taken under regulation 18(1), unless its supervisory authority notifies it in writing that such a record is not required. Regulation 18 text read contains no review frequency. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 18, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/18 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg18-28-33-no-prescribed-model.001` | verified | As read on 24 October 2026, regulations 18, 28 and 33 of the Money Laundering Regulations 2017 prescribe no scoring method, no weighting scheme and no number of rating bands. This is a statement about the text read, not a legal opinion on other instruments. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 28, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/28 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg28-11-ongoing-monitoring.001` | verified | Regulation 28(11) requires ongoing monitoring of a business relationship, including (a) scrutiny of transactions to ensure they are consistent with the relevant person's knowledge of the customer, the customer's business and risk profile, and (b) reviews of existing records and keeping the documents or information obtained for customer due diligence up to date. Neither limb states a review frequency. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 28, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/28 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg28-12-extent-reflects-risk-assessment.001` | verified | Regulation 28(12) provides that the ways in which a relevant person complies with the requirement to take customer due diligence measures, and the extent of the measures taken, must reflect the risk assessment carried out under regulation 18(1) and its assessment of the level of risk arising in any particular case, and may differ from case to case. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 28, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/28 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg28-13-case-risk-factors.001` | verified | Regulation 28(13) requires a relevant person, in assessing the level of risk in a particular case, to take account of factors including, among other things, the purpose of an account, transaction or business relationship, the level of assets to be deposited or the size of the transactions, and the regularity and duration of the business relationship. The list is expressly non-exhaustive. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 28, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/28 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg28-16-demonstrate-appropriate.001` | verified | Regulation 28(16) requires a relevant person to be able to demonstrate to its supervisory authority that the extent of the customer due diligence measures it has taken is appropriate in view of the risks of money laundering and terrorist financing, including risks identified by its regulation 18(1) risk assessment and by its supervisory authority. Regulation 28(17) disapplies paragraph (16) for the National Savings Bank and the Director of Savings. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 28, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/28 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg33-1-fact-based-and-assessment-based-cases.001` | verified | Regulation 33(1) requires enhanced customer due diligence and enhanced ongoing monitoring in listed cases. Paragraph (a) (a case identified as high risk by the relevant person under regulation 18(1) or in supervisory information) and paragraph (g) (any other case that by its nature can present a higher risk) depend on the firm's assessment. Paragraph (b) (a person established in a FATF call for action country), paragraph (c) (correspondent relationships caught by regulation 33(1)(c), in accordance with regulation 34, whose own scope conditions the guide does not analyse; not every correspondent relationship with a credit or financial institution is asserted to be caught), paragraph (d) (a customer determined to be a PEP, family member or known close associate), paragraph (e) (false or stolen identification where the firm proposes to continue dealing) and paragraph (f) (unusual transactions) turn on facts, not on a rating. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 33, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/33 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg33-1b-call-for-action-and-exception.001` | verified | Regulation 33(1)(b) applies to a business relationship with a person established in a FATF call for action country, or a relevant transaction where either party is so established. Regulation 33(3)(a) defines the term as a country named on the FATF list of High-Risk Jurisdictions subject to a Call for Action as that list has effect from time to time. Regulation 33(2) gives a narrow exception for a branch or majority owned subsidiary of an entity established in a third country where its three conditions are met. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 33, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/33 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg33-1b-wording-changed-30-june-2026.001` | verified | The wording of regulation 33(1)(b) changed with effect from 30 June 2026 (words substituted by SI 2026/621 regulation 19). The page for regulation 33 shows no further changes to its text yet to be applied. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 33, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/33 | 2026-10-24 |
| `customer-risk-score-decision-framework.reg33-7-risk-factors-not-always-high.001` | verified | Regulation 33(7) requires relevant persons, in making the assessment referred to in regulation 33(6) of whether there is a high risk of money laundering or terrorist financing, to bear in mind that the presence of one or more risk factors may not always indicate a high risk. It does not address suspicion or exit; the guide's statement that a high score does not itself establish suspicion or require exit is FinCrimeRadar assessment. | Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 33, as revised (UK Government (legislation.gov.uk)) https://www.legislation.gov.uk/uksi/2017/692/regulation/33 | 2026-10-24 |
| `customer-risk-score-decision-framework.find-status-existing-requirements.001` | verified | The FCA's findings page published on 11 November 2025 states that its purpose is to help firms reflect on how they are meeting the existing risk assessment requirements, and that good practice often goes beyond the minimum regulatory requirements. It does not state that the examples create new rules. | FCA, Risk assessment processes and controls in firms: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/risk-assessment-processes-and-controls-firms-our-findings | 2026-10-24 |
| `customer-risk-score-decision-framework.find-weightings-subfactors-joined-up.001` | verified | The FCA found that some firms have used sub-factors and weightings to tailor their customer risk assessment process, and lists as good practice reflecting the risks identified in the business-wide risk assessment in the customer risk assessment through weightings or sub-factors. | FCA, Risk assessment processes and controls in firms: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/risk-assessment-processes-and-controls-firms-our-findings | 2026-10-24 |
| `customer-risk-score-decision-framework.find-cra-feeds-cdd-tm.001` | verified | The FCA lists as good practice customer risk assessments that directly affect firms' customer due diligence, transaction monitoring and other processes and controls used to mitigate identified risks. | FCA, Risk assessment processes and controls in firms: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/risk-assessment-processes-and-controls-firms-our-findings | 2026-10-24 |
| `customer-risk-score-decision-framework.find-cra-mi-senior-committees.001` | verified | The FCA lists as good practice customer risk assessment management information being provided to senior management committees for discussion. | FCA, Risk assessment processes and controls in firms: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/risk-assessment-processes-and-controls-firms-our-findings | 2026-10-24 |
| `customer-risk-score-decision-framework.find-document-and-approve-methodology-changes.001` | verified | The FCA lists as good practice firms documenting risk assessment methodologies in detail and formally logging, discussing and approving changes. The item refers to risk assessment methodologies generally and does not name customer scoring models. | FCA, Risk assessment processes and controls in firms: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/risk-assessment-processes-and-controls-firms-our-findings | 2026-10-24 |
| `customer-risk-score-decision-framework.find-regular-review-quarterly-or-triggered.001` | verified | The FCA lists as good practice firms reviewing their risk assessment models and processes, and quarterly or triggered updates to risk assessments. The FCA presents these as examples of good practice. The statutory text read (regulations 18 and 28) names no review frequency, so quarterly updating is not a legal minimum. | FCA, Risk assessment processes and controls in firms: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/risk-assessment-processes-and-controls-firms-our-findings | 2026-10-24 |
| `customer-risk-score-decision-framework.find-poor-limited-testing-on-change.001` | verified | The FCA lists as poor practice some firms carrying out limited or no testing and reviews of risk assessment processes when they make enhancements, upgrades or automation. The item uses the general words "risk assessment processes" and does not address validation of a customer scoring model. | FCA, Risk assessment processes and controls in firms: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/risk-assessment-processes-and-controls-firms-our-findings | 2026-10-24 |
| `customer-risk-score-decision-framework.find-poor-growth-and-rapid-expansion.001` | verified | The FCA lists as poor practice some firms not developing their customer risk assessments in line with business growth to ensure scalability, consistency and accuracy, and some firms rapidly expanding product, service and customer type without considering and ensuring that controls remain appropriate and effective beforehand. The second item does not use the terms business-wide risk assessment, customer risk assessment or risk assessment. | FCA, Risk assessment processes and controls in firms: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/risk-assessment-processes-and-controls-firms-our-findings | 2026-10-24 |
| `customer-risk-score-decision-framework.find-poor-static-assessment.001` | verified | The FCA lists as poor practice risk assessments that are not sufficiently dynamic, which could lead to outdated risk profiles. The item uses the general words "risk assessments". | FCA, Risk assessment processes and controls in firms: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/risk-assessment-processes-and-controls-firms-our-findings | 2026-10-24 |
| `customer-risk-score-decision-framework.find-cra-coverage-and-generic-wording.001` | verified | The guide states that the FCA findings page covers customer risk assessment briefly and that most of its items use the words "risk assessment" without distinguishing the firm from the customer, and that the page does not mention overrides, thresholds, risk bands, data quality, validation, scoring calibration or double counting. Basis: an item by item review of every good and poor practice tab on 24 October 2026, followed by a second pass that classified each item as business-wide, customer or generic in its own wording. |  ()  | 2026-10-24 |
| `customer-risk-score-decision-framework.mltm-8-1-reg28-12-13.001` | verified | Chapter 8 of the FCA's January 2025 review (paragraph 8.1, page 26) states that firms are responsible for conducting risk assessments of their customers in line with regulation 28(12) and (13) of the Money Laundering Regulations, with further support in paragraph 3.2.3 of the FCA Financial Crime Guide. | FCA, Assessing and reducing the risk of Money Laundering Through the Markets, January 2025 (Financial Conduct Authority) https://www.fca.org.uk/publication/corporate/money-laundering-through-markets-review-january-2025.pdf | 2026-10-24 |
| `customer-risk-score-decision-framework.mltm-cs17-structure.001` | verified | Case Study 17 (page 28 of the FCA's January 2025 review) describes one firm's spreadsheet, completed by the onboarding team, with detailed questions and risk scoring for six categories weighted as follows: product and service 10%, customer type 20%, customer industry 10%, geographical 30%, relationship structure 5%, and adverse media and PEP 25% (total 100%). The total score aligns to a high, medium or low rating and determines the level of due diligence to be completed. The spreadsheet alerts the reader when escalation to the MLRO for approval is needed, has a section for manual overrides and their rationale, and prompts the user to consider other risk factors that would require additional action. | FCA, Assessing and reducing the risk of Money Laundering Through the Markets, January 2025 (Financial Conduct Authority) https://www.fca.org.uk/publication/corporate/money-laundering-through-markets-review-january-2025.pdf | 2026-10-24 |
| `customer-risk-score-decision-framework.mltm-8-8-reasonable-approach.001` | verified | Paragraph 8.8 of the FCA's January 2025 review states that Case Study 17 illustrates a reasonable approach to calculating risk ratings. The review is a sample of wholesale brokers. | FCA, Assessing and reducing the risk of Money Laundering Through the Markets, January 2025 (Financial Conduct Authority) https://www.fca.org.uk/publication/corporate/money-laundering-through-markets-review-january-2025.pdf | 2026-10-24 |
| `customer-risk-score-decision-framework.mltm-8-4-8-5-observations.001` | verified | The FCA's January 2025 review (paragraphs 8.4 and 8.5, page 27) observed that most firms considered a variety of risk factors and several weighted their calculations; that most assessed firms failed to document the customer risk assessment methodology in policies or procedures; that some firms automatically assigned certain client types as low risk regardless of other risk factors; that one firm determined customers' risk rating upon completion of due diligence rather than using the customer risk assessment to determine the level of due diligence; and that some firms based the assessment solely on customer jurisdiction. | FCA, Assessing and reducing the risk of Money Laundering Through the Markets, January 2025 (Financial Conduct Authority) https://www.fca.org.uk/publication/corporate/money-laundering-through-markets-review-january-2025.pdf | 2026-10-24 |
| `customer-risk-score-decision-framework.mltm-8-6-rationale-overrides.001` | verified | Paragraph 8.6 of the FCA's January 2025 review states that few firms adequately documented an appropriate rationale for the risk rating of a customer, particularly where updated risk factors or trigger events, management overrides and periodic reviews had taken place, and that evidence of appropriate escalations, decisions taken and any quality assurance checks completed were often not evident. | FCA, Assessing and reducing the risk of Money Laundering Through the Markets, January 2025 (Financial Conduct Authority) https://www.fca.org.uk/publication/corporate/money-laundering-through-markets-review-january-2025.pdf | 2026-10-24 |
| `customer-risk-score-decision-framework.mltm-8-9-good-poor-practices.001` | verified | The FCA's January 2025 review (paragraph 8.9 and its lists, page 28) states an expectation that firms have a formal, robust method for considering, assessing and determining customer risk; lists as good practice a clear audit trail of customer risk rating overrides and rationale; and lists as poor practice customer risk assessment scores predominantly based on one risk factor, for example jurisdiction, and waiting for periodic reviews or file refreshes to update risk ratings where new information and changes to risks have been identified. | FCA, Assessing and reducing the risk of Money Laundering Through the Markets, January 2025 (Financial Conduct Authority) https://www.fca.org.uk/publication/corporate/money-laundering-through-markets-review-january-2025.pdf | 2026-10-24 |
| `customer-risk-score-decision-framework.mltm-8-3-trigger-events.001` | verified | Paragraph 8.3 of the FCA's January 2025 review (page 26) records that some firms only considered changes to geographical risk during the customer periodic review, which could result in the customer risk rating not accurately considering interim information, and states that firms should consider the events that would trigger a review or customer risk assessment update. | FCA, Assessing and reducing the risk of Money Laundering Through the Markets, January 2025 (Financial Conduct Authority) https://www.fca.org.uk/publication/corporate/money-laundering-through-markets-review-january-2025.pdf | 2026-10-24 |
| `customer-risk-score-decision-framework.mltm-9-9-review-cycles.001` | verified | Paragraph 9.9 of the FCA's January 2025 review (page 30) records that firms use a cycle of periodic customer reviews most often determined on a 1, 3 or 5 year basis according to customer risk level, and that several firms trigger a KYC refresh on events such as a SAR being raised, screening or monitoring alerts, new information, new products and changes of customer circumstances. It is an observation, not a requirement. | FCA, Assessing and reducing the risk of Money Laundering Through the Markets, January 2025 (Financial Conduct Authority) https://www.fca.org.uk/publication/corporate/money-laundering-through-markets-review-january-2025.pdf | 2026-10-24 |
| `customer-risk-score-decision-framework.fcg-3-2-3-poor-practice-examples.001` | verified | FCG 3.2.3 lists as examples of poor practice: an inappropriate risk classification system that makes it almost impossible for a relationship to be classified as high risk; higher risk countries allocated low-risk scores to avoid enhanced due diligence measures; relationship managers being able to override customer risk scores without sufficient evidence to support their decision; risk assessments on money laundering unduly influenced by the potential profitability of new or existing relationships; the firm being unable to evidence why customers are rated as high, medium or low risk; and a UK branch or subsidiary relying on group risk assessments without assessing their compliance with UK requirements. | FCA Handbook, Financial Crime Guide, FCG 3.2.3 Risk assessment (Financial Conduct Authority (FCA Handbook)) https://handbook.fca.org.uk/handbook/fcg3/fcg3s2 | 2026-10-24 |
| `customer-risk-score-decision-framework.fcg-3-2-3-good-practice-examples.001` | verified | FCG 3.2.3 lists as examples of good practice evidence that the firm's risk assessment informs the design of its anti-money laundering controls; consideration of the risk associated with individual business relationships taking account of factors such as company structures, political connections, country risk, the customer's or beneficial owner's reputation, source of wealth, source of funds, expected account activity, products and services, transactions, delivery channels, sector risk and involvement in public contracts; and identifying and managing the risk that a relationship manager becomes too close to customers to take an objective view. | FCA Handbook, Financial Crime Guide, FCG 3.2.3 Risk assessment (Financial Conduct Authority (FCA Handbook)) https://handbook.fca.org.uk/handbook/fcg3/fcg3s2 | 2026-10-24 |
| `customer-risk-score-decision-framework.fcg-regular-review-wording.001` | verified | FCG 3.2.3 states that firms must regularly review their risk assessment to ensure it remains current. FCG 2.2.4 states that firms should regularly review both their business-wide and individual risk assessments to ensure they remain current. The word "regularly" is the Financial Crime Guide's wording and does not appear in regulation 18. | FCA Handbook, Financial Crime Guide, FCG 3.2.3 Risk assessment (Financial Conduct Authority (FCA Handbook)) https://handbook.fca.org.uk/handbook/fcg3/fcg3s2 ; also: FCA Handbook, Financial Crime Guide, FCG 2.2.4 Risk assessment https://handbook.fca.org.uk/handbook/fcg2/fcg2s2 | 2026-10-24 |
| `customer-risk-score-decision-framework.fcg-1-1-status.001` | verified | FCG 1.1.7 states that the Financial Crime Guide contains general guidance as defined in section 139B FSMA, that the guidance is not binding, and that the FCA will not presume that a firm's departure from it indicates a breach of its rules. FCG 1.1.8 states that firms can comply with their financial crime obligations in ways other than following the good practice set out in the Guide. | FCA Handbook, Financial Crime Guide, FCG 1.1 What is the FCG? (Financial Conduct Authority (FCA Handbook)) https://handbook.fca.org.uk/handbook/fcg1/fcg1s1 | 2026-10-24 |
| `customer-risk-score-decision-framework.methodology-statement-source-reading.001` | verified | The guide states that the statutory text and FCA web pages were read on 24 October 2026; that the January 2025 FCA review was read from its PDF with the text extracted locally and page numbers matched to the printed page numbers; and that the good practice and poor practice columns of FCG 3.2.3 were attributed from the Handbook page table markup because plain text extraction loses the column. These statements describe the reading actually performed in the drafting session. |  ()  | 2026-10-24 |

The ledger records each claim as verified against the cited source on the date shown. That is Claude's sourcing record, not an independent review. The reviewer should treat every row as unproven until the reviewer has opened the source.

## 7. Sources section of the page (verbatim, with links)

```text
Sources and methodology

Scope: UK customer risk assessment under the Money Laundering Regulations 2017 (regulations 18, 28 and 33) and the FCA's published findings and Handbook guidance on it. It does not cover business-wide risk assessment design, regulation 31, regulation 35, JMLSG guidance, other jurisdictions or the exit decision. This is decision support for practitioners, not legal advice.

Method: The statutory text and FCA web pages were read on 24 October 2026. The January 2025 FCA review was read from its PDF, with the text extracted locally and the page numbers matched to the printed page numbers. The good practice and poor practice columns of FCG 3.2.3 were attributed from the Handbook page's own table markup, because plain text extraction loses the column. A first pass at the FCA findings page was followed by a second pass that checked, item by item, whether each item names customer risk assessment, business-wide risk assessment or only risk assessment in general.

Evidence separation: Source blocks state what an authority establishes. Application blocks are FinCrimeRadar analysis. Recommendation blocks are operational judgements and are labelled as ours. The nine layers, seven control points, override loop and change-control cycle are FinCrimeRadar designs, not a regulator's.

Limits: The FCA findings page covers customer risk assessment briefly, and most items use the words "risk assessment" without distinguishing the firm from the customer. Case Study 17 is one firm, and the markets review sampled wholesale brokers. No source read sets a validation standard, a double counting test or an acceptable override rate. Scenario figures are fictional.

- Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 18, Risk assessment by relevant persons, as revised , read 24 October 2026, page stating it is up to date with changes in force on or before 21 October 2026.

- The same Regulations, regulation 28, Customer due diligence measures, paragraphs 11, 12, 13 and 16, as revised , read 24 October 2026, up to date to 20 October 2026.

- The same Regulations, regulation 33, Obligation to apply enhanced customer due diligence, as revised and amended with effect from 30 June 2026 by SI 2026/621 , read 24 October 2026, up to date to 22 October 2026.

- Financial Conduct Authority, Risk assessment processes and controls in firms: our findings , published and last updated 11 November 2025.

- Financial Conduct Authority, Assessing and reducing the risk of Money Laundering Through the Markets, January 2025, Chapter 8 (pages 26 to 28) including Case Study 17, and paragraph 9.9 (page 30) .

- FCA Handbook, Financial Crime Guide, FCG 2.2.4, Risk assessment , cited by paragraph.

- FCA Handbook, Financial Crime Guide, FCG 3.2.3, Risk assessment , cited by paragraph.

- FCA Handbook, Financial Crime Guide, FCG 1.1, What is the FCG? (paragraphs 1.1.7 and 1.1.8) , cited by paragraph.

Last reviewed: 24 October 2026. Recheck when the FCA publishes further findings on customer risk assessment, when regulation 28 or 33 is amended again, and if any authority sets a validation standard or an override expectation.
```

## 8. Scenarios and graded options (verbatim from the page)

CLAUDE.md section 10 requires each scenario and feedback string to separate Source (what the authority establishes), Application (how FinCrimeRadar applies it to the facts) and Recommendation (the operational judgement). The reviewer should say where any grade or feedback string states an inference as though the authority said it.

### Scenario 1 (verbatim page text, including option grading and Source / Application / Recommendation reasoning)

```text
Worked scenario 1 · Model applicability
The model that was approved for someone else

The engine will score anyone. That is not the same as being valid for them.

Composite scenario for teaching. All figures are fictional. It does not describe a real firm or customer.

- The firm's customer risk model was approved twenty months ago for one population: sole traders and small companies holding a standard business account.
- The firm has now launched a payments account for online marketplace sellers, many based overseas and paid by marketplace payouts. The product and the customer type are both new.
- The engine scored the new customers without error. It has no value for the new product, so that factor falls back to its standard setting, and the new customer type is filed under "other", which scores as neutral.
- After six weeks, 92% of the new segment is rated low or medium. A reviewer in the MLRO's team looked at 12 files and would have rated 3 of them higher.
- No impact assessment was written before launch. The model's next scheduled review is in four months.

What is the most defensible current decision?

Keep scoring the new segment. The engine ran without error, the ratings look plausible, and the model's scheduled review is in four months.
Stop onboarding the new segment until a replacement model has been built, tested and approved, and take no other step in the meantime.
Treat the model as unvalidated for the segment: write the impact assessment, apply interim controls, test, and get approval before relying on it.
Keep using the score and have a second analyst review every new-segment customer the model rates high, because the high band is where the risk sits and the rest can wait for the model review.

Record decision

How each option grades

Not supported on the sources Keep scoring the new segment. The engine ran without error, the ratings look plausible, and the model's scheduled review is in four months.

Source
The FCA lists as poor practice limited or no testing and review of risk assessment processes when firms make enhancements, upgrades or automation, and the rapid expansion of products, services and customer types without first ensuring controls remain appropriate and effective. It also lists customer assessments not developed in line with business growth. [4] Regulation 28(12) ties the extent of due diligence to the risk assessments and to the assessment of risk in the particular case. [2]

Application
A result with no error is not evidence of suitability. Two inputs for this segment are defaults, not assessments, so a low or medium rating partly records what the model does not know. The FCA items describe risk assessment processes generally and do not name scoring models, so reading them across to this model is our application.

Recommendation
Do not extend reliance on the output to the segment until applicability has been assessed and recorded. A scheduled review in four months does not answer the question for the customers being onboarded now. This is a FinCrimeRadar recommendation.

Defensible but incomplete Stop onboarding the new segment until a replacement model has been built, tested and approved, and take no other step in the meantime.

Source
The expectation running through these FCA examples is that controls stay appropriate and effective as a firm expands, and the FCA lists failing to consider that beforehand as poor practice. [4] Nothing in the regulations text read requires a pause, or any particular model. [2]

Application
A pause can be a sound commercial choice and it does protect the firm. It is incomplete as an answer. It does nothing about the customers already onboarded, who are in the book and rated on defaults, and it forgoes interim controls that could cover the gap while the model is rebuilt. It also assumes the fix is a new model before anyone has established what is wrong.

Recommendation
Keep it in reserve for the case where interim controls cannot be made to work. It is a fallback and not the first response. This is a FinCrimeRadar recommendation.

Supported by the sources and the facts Treat the model as unvalidated for the segment: write the impact assessment, apply interim controls, test, and get approval before relying on it.

Source
The FCA lists as good practice documenting methodologies and formally logging, discussing and approving changes, and as poor practice the absence of testing when firms change or automate their processes. [4] In Case Study 17 the calculated rating set the level of due diligence, and the process carried a controlled route for overrides and escalation. [5] Regulation 28(16) requires the firm to be able to demonstrate that its measures are appropriate in view of the risks. [2]

Application
The impact assessment asks which factors, values, bands and consequences relate to the new population, which inputs defaulted, and what a sample shows. Interim controls cover the period before the model is revalidated: a manual rating review wherever an input defaulted, for example, and a temporary floor on the treatment. Testing checks the factors and bands against the new segment, and approval sits with the body that approved the model. This sequence is our assessment. No source read sets it.

Recommendation
Do it in that order and record each step. Reliance on the model for the new segment resumes when the approval says so, and the scope of the approval is written down. This is a FinCrimeRadar recommendation.

Defensible but incomplete Keep using the score and have a second analyst review every new-segment customer the model rates high, because the high band is where the risk sits and the rest can wait for the model review.

Source
FCG 3.2.3 lists as poor practice a risk classification system that makes it almost impossible for a relationship to be rated high, and the markets review observed some client types being assigned low risk automatically regardless of other risk factors. [7] [5]

Application
Reviewing only the high band assumes the model's ranking is right. The facts point the other way. Defaulted inputs push ratings down, so the wrongly rated customers are most likely in the bands nobody is looking at. A second look at the low and medium bands, in a sample weighted towards files where an input defaulted, is what tests that.

Recommendation
Sample across all bands. Keep the review of the high band, but do not mistake it for a test of the model. This is a FinCrimeRadar recommendation.

Counterfactual: change one fact

The new product is a rebranded variant of an existing one, sold to the same customer type, using the same data sources and the same verification. The impact assessment can then be short, and may conclude that the approved model remains applicable. The documented applicability conclusion is still needed, because the decision is about recorded reasoning and not about length. The fact that moved the decision was whether the model's inputs still mean what they meant when it was approved.

What Would Change My Decision?

Towards lighter controls: an impact assessment showing the factors and data apply to the segment unchanged, no defaulted inputs, and a sample re-rating that agrees with the model across all bands.

Towards heavier controls: a sample re-rating showing systematic under-rating, an unreliable data source for the segment, growth outrunning the interim reviews, or a supervisory communication about the segment.

Decision Record

FactsModel approved for a different population. New product and customer type launched. Two inputs default. 92% of the segment rated low or medium. Three of twelve reviewed files under-rated. No impact assessment.AssumptionsTwelve files is too few to estimate a rate. The defaults explain at least part of the under-rating, until the sample shows otherwise.IndicatorsA product factor with no value for the product. A customer type that scores neutral because it is "other". No testing before launch.MitigantsManual rating review wherever an input defaulted, a temporary floor on the treatment, weekly sample re-rating across all bands, and continued onboarding under those controls.DecisionThe model is not relied on for the new segment until the impact assessment, testing and approval are complete. Interim controls apply now, with an owner and a date.RationaleThe engine's output does not show that the model is valid for this population. The firm can show what it did about that, in what order and with whose approval, which is what regulation 28(16) asks it to be able to demonstrate.
```

Graded options as coded in the page (grade values are what the page awards):

| Value | Grade | Label | Option text |
| --- | --- | --- | --- |
| continue | unsupported | Not supported on the sources | Keep scoring the new segment. The engine ran without error, the ratings look plausible, and the model's scheduled review is in four months. |
| stop | incomplete | Defensible but incomplete | Stop onboarding the new segment until a replacement model has been built, tested and approved, and take no other step in the meantime. |
| controlled | best | Supported by the sources and the facts | Treat the model as unvalidated for the segment: write the impact assessment, apply interim controls, test, and get approval before relying on it. |
| highonly | incomplete | Defensible but incomplete | Keep using the score and have a second analyst review every new-segment customer the model rates high, because the high band is where the risk sits and the rest can wait for the model review. |

### Scenario 2 (verbatim page text, including option grading and Source / Application / Recommendation reasoning)

```text
Worked scenario 2 · Override pattern
The same reason, again and again

Each file looks defensible. The pattern may not be.

Composite scenario for teaching. All figures are fictional. It does not describe a real firm or customer.

- In one quarter the model rated 620 business customers high. In the Commercial Services unit, 71 of 240 high ratings (30%) were overridden downwards. Across all other units, 12 of 380 (3%).
- 58 of the 71 overrides used the same reason code, "established relationship".
- Every one of the 71 files carries a rationale and an approval. Some cite evidence, such as source of wealth documents. Others restate the reason code in a sentence.
- 61 of the 71 were approved by two senior managers in the unit's own reporting line. The unit is measured on time to onboard.
- The quarterly MI reports total overrides for the firm. It does not break them down by reason, unit or approver. The MLRO has seen the figures only because an analyst built a separate report.

What is the most defensible current decision?

Stop all downward overrides across the firm until the model is rebuilt, because the pattern shows the override process cannot be trusted.
Keep the files, sample the affected cases, test the reason code and approvers for conflicts, and report the pattern as MI and a possible model remediation trigger.
Accept the pattern. Every one of the 71 files carries a rationale and an approval, so the control has worked as designed and the unit is simply a lower risk book than the others.
Review all 71 files one by one and reverse the overrides that are not adequately evidenced, then close the matter once the reversals are done.

Record decision

How each option grades

Not supported on the sources Stop all downward overrides across the firm until the model is rebuilt, because the pattern shows the override process cannot be trusted.

Source
The FCA lists a clear audit trail of customer risk rating overrides and their rationale as good practice, and Case Study 17 has a section for overrides. [5] What FCG 3.2.3 lists as poor practice is overriding without sufficient evidence, not overriding as such. [7]

Application
The sources put the line at evidence, not at the existence of overrides. A firm-wide ban removes the route by which a rating that is wrong for a particular customer gets corrected, and pushes judgement into editing inputs, which is harder to see than an override. It also treats a finding about one unit as proof about all of them, when the figures say otherwise: 3% everywhere else.

Recommendation
If the risk is judged high enough to act before the review finishes, put targeted conditions on the affected reason code, such as an extra approver, and keep the control itself. This is a FinCrimeRadar recommendation.

Supported by the sources and the facts Keep the files, sample the affected cases, test the reason code and approvers for conflicts, and report the pattern as MI and a possible model remediation trigger.

Source
The markets review found that few firms adequately documented the rationale for a rating where management overrides had taken place, and that evidence of escalation, decisions and quality assurance was often not evident. [5] FCG 3.2.3 lists risk assessments unduly influenced by the potential profitability of relationships, and relationship managers too close to customers to take an objective view, as poor practice. [7] The FCA lists customer risk assessment MI provided to senior management committees as good practice. [4]

Application
No source says what concentration of overrides is acceptable, or that repeated overrides signal a model defect. That reading is our assessment, and it rests on a plain point. An override is a disagreement between the model and a person, and a cluster means the same disagreement keeps arising. The cause could be a factor the model lacks, such as relationship history; weak data; inconsistent practice; or commercial pressure. Sampling is what tells those apart, and the facts leave all four open.

Recommendation
Preserve the files. Sample the affected cases for evidence quality and approval quality, across the 58 that share the reason and the 13 that do not. Check who approved and whether they have a stake in the result. Compare outcomes: do the overridden customers behave like the model's low and medium customers? Report the pattern to the governance forum as MI and as a possible trigger for model remediation, and decide there whether "established relationship" is a genuine risk-reducing factor the model should carry or a convenient label. This is a FinCrimeRadar recommendation.

Not supported on the sources Accept the pattern. Every one of the 71 files carries a rationale and an approval, so the control has worked as designed and the unit is simply a lower risk book than the others.

Source
FCG 3.2.3 lists as poor practice a firm being unable to evidence why customers are rated as they are, risk assessments unduly influenced by the potential profitability of relationships, and relationship managers too close to customers to take an objective view. [7]

Application
A file-by-file test asks whether this override was acceptable. The facts raise a different question: why one unit overrides roughly ten times as often as the rest, on one reason, approved within its own reporting line, while being measured on speed. Every file passing does not answer that. A control can work as designed and still be designed in a way that allows the pattern.

Recommendation
Treat the pattern as a finding in its own right. Individual files passing is where the review starts and not where it ends. This is a FinCrimeRadar recommendation.

Defensible but incomplete Review all 71 files one by one and reverse the overrides that are not adequately evidenced, then close the matter once the reversals are done.

Source
The markets review found that evidence of escalations, decisions taken and quality assurance checks was often not evident where overrides had taken place. [5]

Application
Reviewing and reversing unsupported overrides corrects the files in front of the reviewer. It does not tell the model owner whether "established relationship" is a real risk-reducing factor the model omits or a convenient label, and it does not examine the approvers. Without that, the next quarter produces the same pattern with better rationales.

Recommendation
Make the file review part of the sample and not the whole response, and carry its findings into the model review. This is a FinCrimeRadar recommendation.

Counterfactual: change one fact

The same 71 overrides are spread across five units, with five different reasons and five different approvers. The pattern points less to a single design gap and more to ordinary variation in individual judgement, though sampling still applies because the aggregate volume is itself notable. The fact that moved the decision was concentration, not volume.

What Would Change My Decision?

Towards stronger action: a sample showing evidence missing or thin across the 58 files, approvers with a stake in the unit's onboarding targets, or overridden customers generating alerts or adverse findings at a higher rate than the model's low and medium customers.

Towards lighter action: a sample showing each override independently evidenced, outcomes in line with the model's lower bands, and MI showing the pattern was a one-off following a book migration.

Decision Record

Facts71 of 240 high ratings overridden downwards in one unit against 12 of 380 elsewhere. 58 share one reason. 61 approved by two managers in the unit's line. MI does not break overrides down.AssumptionsThe rationales are genuine attempts to record reasons, not fabrications. The cause is not yet known.IndicatorsConcentration by unit, reason and approver. A unit measured on speed. Reporting that hides the pattern.MitigantsFiles preserved, a stratified sample under review, an extra approver on the affected reason code pending findings, and a breakdown added to the next MI pack.DecisionThe pattern is reported to the governance forum as MI and a possible model remediation trigger. Individual overrides stand unless the sample shows them unsupported.RationaleIndividual files do not explain a concentration. The sample tests the four candidate causes, and the forum, not the unit, decides whether the model or the practice changes.
```

Graded options as coded in the page (grade values are what the page awards):

| Value | Grade | Label | Option text |
| --- | --- | --- | --- |
| banall | unsupported | Not supported on the sources | Stop all downward overrides across the firm until the model is rebuilt, because the pattern shows the override process cannot be trusted. |
| pattern | best | Supported by the sources and the facts | Keep the files, sample the affected cases, test the reason code and approvers for conflicts, and report the pattern as MI and a possible model remediation trigger. |
| accept | unsupported | Not supported on the sources | Accept the pattern. Every one of the 71 files carries a rationale and an approval, so the control has worked as designed and the unit is simply a lower risk book than the others. |
| reverse | incomplete | Defensible but incomplete | Review all 71 files one by one and reverse the overrides that are not adequately evidenced, then close the matter once the reversals are done. |
## 9. Knowledge check: questions, options and the answer the page marks correct

**1. In the FCA's Case Study 17, what did the firm's onboarding spreadsheet do besides turning weighted category scores into a high, medium or low rating?**

- a) It flagged when escalation to the MLRO was needed and held a section for manual overrides and their rationale.  **[page marks this correct]**
- b) It set each customer's next review date at one, three or five years with no manual input, so that nobody needed to decide.
- c) It fixed the rating to the weighted score and locked it, so that an analyst could not record a different view for any reason.

**2. A model gives a low rating to a customer established in a country on the FATF Call for Action list, because geography has a small weight. What follows under regulation 33?**

- a) The low rating prevails, because the Regulations are risk based and the firm's own assessment of the customer was low.
- b) Enhanced due diligence applies only if the score also reaches the high band.
- c) Regulation 33(1)(b) still requires enhanced due diligence, subject to its narrow exception, whatever the score says.  **[page marks this correct]**

**3. How does the FCA present quarterly or triggered updates to risk assessments?**

- a) As a minimum frequency set by regulation 28 of the Money Laundering Regulations.
- b) As an example of good practice, not a legal minimum.  **[page marks this correct]**
- c) As a requirement in FCG 3.2.3 that applies to every customer rating without exception.

**4. Which of these does FCG 3.2.3 list as an example of poor practice?**

- a) Relationship managers able to override scores without sufficient evidence.  **[page marks this correct]**
- b) Using sub-factors and weightings to tailor a customer risk assessment to the business.
- c) Providing customer risk assessment management information to senior management committees.

**5. What does regulation 28(12) tie the extent of customer due diligence to?**

- a) The numerical score that the firm's customer risk model produces.
- b) The firm's regulation 18(1) risk assessment and its assessment of the risk in the particular case.  **[page marks this correct]**
- c) The customer's position in a three-band rating scale.
## 10. Outcome record (completed 30 December 2026 from the founder-reported review; earlier HOLD preserved in the update note at the top)

| Field | Value |
| --- | --- |
| Reviewer and tool | ChatGPT (independent of the Claude Code session), as reported by the founder |
| Review date | 30 December 2026 |
| Head SHA reviewed | `3460663c540c871f45451d1ea1cbc2c2b4416bf3` (PR #74) |
| Verdict (PASS or HOLD) | PASS (remediation review). Earlier verdict on main `a8c01f4`, same date: HOLD pending bounded corrections, preserved above |
| Unresolved findings | None reported |
| Corrections required before approval | None outstanding. One clarification requested with the PASS (a low score alone does not establish incorrect treatment, only an omitted mandatory EDD does), applied after the reviewed SHA and recorded in `docs/review-queue/remediation-2026-12-30-crs-di.md` |

This PASS is an independent regulatory review outcome. It is not founder editorial approval, and none is recorded.
