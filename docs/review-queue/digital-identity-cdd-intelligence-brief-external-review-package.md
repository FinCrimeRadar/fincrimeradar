# Digital Identity and Customer Due Diligence intelligence brief, external regulatory review package

Status: **PREPARED, NOT REVIEWED. No external review outcome exists for this page and none is recorded here.** The outcome section at the end is blank. Only the founder records a reviewer name, date and verdict, after a human has run the review outside Claude Code (CLAUDE.md sections 7 and 15). The `PASS` in the source pack (section 8, Codex, 6 October 2026) is a queue-gate decision that the topic may proceed to drafting. It is not an independent review of the published page and must not be described as one.

Update, 30 December 2026: an independent ChatGPT review of main `a8c01f4` (reported by the founder) held this page pending bounded corrections. The corrections are listed in `docs/review-queue/remediation-2026-12-30-crs-di.md`. The claim, scenario and quiz sections below describe main `a8c01f4` and are superseded where that record says so. No PASS is recorded and the outcome table remains blank.

Page: `digital-identity-cdd-intelligence-brief.html` (public URL `https://fincrimeradar.org/digital-identity-cdd-intelligence-brief.html`). Prepared on 30 December 2026 against `main` at `9c1f4ec5114304b4d430203094e323bf154a7668`. Source pack: `docs/review-queue/digital-identity-cdd-source-pack.md`. Evidence date of the page: 6 October 2026. The page text has not changed in substance since publication on 6 October 2026; later commits changed navigation, consent, byline and accessibility markup only (`git log` for the file lists them). Review batch: `docs/review-queue/external-review-batch-2026-12-30.md`.

## 1. What the reviewer is being asked to decide

The page argues that a digital identity verification result evidences one proposition (individual identity, within a certified service's role and scope) and that it does not by itself complete customer due diligence under regulation 28 of the Money Laundering Regulations 2017. It introduces the Proof Boundary Record, a FinCrimeRadar model for recording what each output of a vendor response does and does not establish. The Proof Boundary Record, the pattern names and the recommended actions are FinCrimeRadar assessments, not authority statements.

## 2. Claims the source pack already marks for independent adversarial review

1. The boundary between satisfying individual identity verification and satisfying regulation 28 as a whole.
2. The treatment of directors, representatives, beneficial owners and corporate customers as distinct subjects.
3. Any explanation of the legal or supervisory weight of the February 2026 approved guidance (regulation 76).
4. Any conclusion about unregistered electronic verification.
5. Any inference from a service's certified role to the status of PEP, sanctions, address or other attribute outputs.
6. Every scenario verdict and feedback string that states whether a CDD duty is complete or remains open.

## 3. Things that may have moved since the 6 October 2026 evidence date

1. The statutory register: services added, removed, or certificate scope changed. The page deliberately names no provider and no count; confirm that no sentence implies a particular service is or is not registered.
2. The certification scheme table (ledger `certification-scheme-live-transition.013`: Gamma scheme 0.4.4 live from 1 July 2025 expiring 1 December 2028, scheme 1.0.1 live from 2 September 2026). Reread the live table.
3. The trust framework version and Part 2 of the Data (Use and Access) Act 2025 commencement or secondary legislation after October 2026.
4. HM Treasury and DSIT guidance of 26 February 2026 and the OfDIA clarification of 20 August 2026: any later revision or withdrawal.
5. Amendments to regulations 28, 40 or 76 (the page cites revised text checked 6 October 2026; SI 2026/621 changed regulation 33 wording from 30 June 2026 and is the type of instrument to look for) and any HM Treasury MLR reform laid since.
6. FCA findings of 8 April 2026 and any later FCA statement on electronic verification.
7. The reviewer's own direct read is the independent check. Do not rely on the retrieval notes in the source pack.

## 4. Exact claims as recorded in the ledger (generated from `verification-ledger.json`, not retyped)

Ledger entries for this page: 13. Statuses: {'verified': 13}

| Ledger ID | Status | Claim text as recorded | Primary source | Verified on |
| --- | --- | --- | --- | --- |
| `digital-identity-cdd.guidance-identity-scope.001` | verified | HM Treasury and DSIT guidance says that where a digital verification service is certified and on the statutory register it can be treated as a reliable source independent of the person whose identity is being verified and as providing an appropriate level of assurance that the person claiming the identity is in fact that person. For an individual customer, a regulated entity may use such a service to verify identity for Regulation 28 purposes, and such services may also be used to verify company directors. | HM Treasury and DSIT, Using digital identities with the Money Laundering Regulations (HM Treasury and Department for Science, Innovation and Technology) https://www.gov.uk/government/publications/using-digital-identities-with-the-money-laundering-regulations/using-digital-identities-with-the-money-laundering-regulations | 2026-10-05 |
| `digital-identity-cdd.guidance-residual-duties.002` | verified | The government guidance says digital identities do not fulfil all customer due diligence requirements. The regulated entity must still assess customer risk, apply enhanced due diligence where appropriate, assess and where appropriate maintain information on purpose and intended nature, meet record-retention requirements and remains ultimately liable for failures to conduct appropriate customer due diligence. | HM Treasury and DSIT, Using digital identities with the Money Laundering Regulations (HM Treasury and Department for Science, Innovation and Technology) https://www.gov.uk/government/publications/using-digital-identities-with-the-money-laundering-regulations/using-digital-identities-with-the-money-laundering-regulations | 2026-10-05 |
| `digital-identity-cdd.reg28-core-and-corporate-duties.003` | verified | Regulation 28 separately requires identification, verification and assessment of the purpose and intended nature of the relationship or occasional transaction. It also contains separate requirements for corporate particulars, ownership and control, beneficial owners and the authority and identity of a person purporting to act for a customer. | Money Laundering Regulations 2017, Regulation 28 (legislation.gov.uk (UK National Archives)) https://www.legislation.gov.uk/uksi/2017/692/regulation/28 | 2026-10-05 |
| `digital-identity-cdd.reg28-risk-monitoring-electronic-id.004` | verified | Regulation 28 requires ongoing monitoring and keeping customer due diligence information current, makes the extent of measures risk-sensitive and demonstrable to the supervisor, defines verification by reference to documents or information from a reliable source independent of the person being verified, and permits electronic identification where the process is secure from fraud and misuse and provides the assurance necessary to manage money-laundering and terrorist-financing risks effectively. | Money Laundering Regulations 2017, Regulation 28 (legislation.gov.uk (UK National Archives)) https://www.legislation.gov.uk/uksi/2017/692/regulation/28 | 2026-10-05 |
| `digital-identity-cdd.reg40-record-retention.005` | verified | Regulation 40 requires a relevant person to retain copies of documents and information obtained to satisfy customer due diligence requirements and sufficient supporting transaction records, subject to the regulation's period, conditions and deletion requirements. | Money Laundering Regulations 2017, Regulation 40 (legislation.gov.uk (UK National Archives)) https://www.legislation.gov.uk/uksi/2017/692/regulation/40 | 2026-10-05 |
| `digital-identity-cdd.reg76-approved-guidance.006` | verified | Under Regulation 76, when deciding whether a relevant requirement was contravened, the designated supervisory authority must consider whether the person followed relevant FCA guidance or guidance issued by another supervisory authority or appropriate body and approved by the Treasury. | Money Laundering Regulations 2017, Regulation 76 (legislation.gov.uk (UK National Archives)) https://www.legislation.gov.uk/uksi/2017/692/regulation/76 | 2026-10-05 |
| `digital-identity-cdd.duaa-service-specific-register.007` | verified | Part 2 of the Data (Use and Access) Act 2025 requires a DVS trust framework and public register, ties registration to a certificate for specified services and requires register changes where a service ceases, a certificate no longer covers it or supplementary-code coverage changes. | Data (Use and Access) Act 2025, Part 2 (legislation.gov.uk (UK National Archives)) https://www.legislation.gov.uk/ukpga/2025/18/part/2 | 2026-10-05 |
| `digital-identity-cdd.register-service-fields.008` | verified | The statutory digital verification services register lists named services and exposes service information including role types, trust-framework version, certificate issue and expiry dates, identity profiles where applicable and supplementary codes. Its role categories include Identity, Attribute, Orchestration, Holder and Component. | Statutory digital verification services register (Office for Digital Identities and Attributes) https://www.access-dvs-register.service.gov.uk/register/all-services | 2026-10-05 |
| `digital-identity-cdd.trust-framework-scope.009` | verified | The UK digital verification services trust framework 1.0 concerns natural-person identities and attributes, uses GPG 45 levels of confidence for identity outcomes and distinguishes certified service roles. The framework warns that a relying organisation using a certified identity service for part of onboarding must not represent its whole onboarding process as certified. | UK digital verification services trust framework 1.0 (Department for Science, Innovation and Technology) https://www.gov.uk/government/publications/uk-digital-verification-services-trust-framework-1-0 | 2026-10-05 |
| `digital-identity-cdd.ofdia-confidence-attributes.010` | verified | OfDIA's August 2026 clarification says the regulated firm selects the GPG 45 level of confidence commensurate with customer risk, and distinguishes an identity outcome from additional attributes such as address information, PEP checks and sanctions screening, whose coverage depends on service role and scope. | OfDIA, How digital verification services can help businesses meet their obligations under the Money Laundering Regulations (Office for Digital Identities and Attributes) https://enablingdigitalidentity.blog.gov.uk/2026/08/20/how-digital-verification-services-can-help-businesses-meet-their-obligations-under-the-money-laundering-regulations/ | 2026-10-05 |
| `digital-identity-cdd.fca-cdd-findings.011` | verified | The FCA's April 2026 multi-firm review says most reviewed firms had documented identity-verification procedures but few gave staff enough practical detail. It separately says several firms distinguished standard CDD from EDD and most tailored CDD to customer risk. The FCA presents clear differentiation and risk-tailored CDD as examples of good practice. | FCA, Firms' customer due diligence processes and controls: our findings (Financial Conduct Authority) https://www.fca.org.uk/publications/good-and-poor-practice/firms-customer-due-diligence-processes-and-controls-our-findings | 2026-10-05 |
| `digital-identity-cdd.guidance-approved-status.012` | verified | The February 2026 HM Treasury and DSIT publication identifies itself as approved guidance for the purposes of compliance with the Money Laundering Regulations. | HM Treasury and DSIT, Using digital identities with the Money Laundering Regulations (HM Treasury and Department for Science, Innovation and Technology) https://www.gov.uk/government/publications/using-digital-identities-with-the-money-laundering-regulations/using-digital-identities-with-the-money-laundering-regulations | 2026-10-06 |
| `digital-identity-cdd.certification-scheme-live-transition.013` | verified | The certification scheme table records Gamma scheme 0.4.4 as live from 1 July 2025 with an expiry date of 1 December 2028, and scheme 1.0.1 as live from 2 September 2026 with no expiry date stated in the table. | Certification scheme for the UK digital identity and attributes trust framework (Office for Digital Identities and Attributes and Department for Culture, Media and Sport) https://www.gov.uk/guidance/certification-scheme-for-the-uk-digital-identity-and-attributes-trust-framework | 2026-10-06 |

All 13 entries are `verified` against the cited source on the dates shown. That is Claude's sourcing record, not an independent review. Several ledger notes already say "flagged for independent regulatory review before publication"; that flag is outstanding.

## 5. Sources section of the page (verbatim, with links)

```text
Sources and methodology
Primary legislation, government guidance, the live statutory register and an FCA review were checked directly. Third-party commentary is excluded from the legal and control conclusions. The Proof Boundary Record and pattern names are FinCrimeRadar assessments.
- HM Treasury and DSIT, Using digital identities with the Money Laundering Regulations , 26 February 2026.
- Money Laundering Regulations 2017, Regulation 28 , current revised text checked 6 October 2026.
- Money Laundering Regulations 2017, Regulation 40 , current revised text checked 6 October 2026.
- Money Laundering Regulations 2017, Regulation 76 , current revised text checked 6 October 2026.
- Data (Use and Access) Act 2025, Part 2 .
- Statutory digital verification services register , checked 6 October 2026.
- UK digital verification services trust framework 1.0 and certification scheme , checked 6 October 2026.
- OfDIA, How digital verification services can help businesses meet their obligations under the Money Laundering Regulations , 20 August 2026.
- FCA, Firms' customer due diligence processes and controls: our findings , 8 April 2026.
Last reviewed: 6 October 2026.
```

## 6. Key analytical sections of the page (verbatim)

These carry the legal and supervisory propositions in prose. The reviewer should challenge each sentence labelled "Established" or "Settled" and confirm that sentences labelled "FinCrimeRadar assessment" are not presented as authority.

### 6.1 Executive assessment

```text
Executive assessment
The United Kingdom's digital verification regime gives regulated firms a clearer route for using certified services in identity verification. The February guidance says a certified service on the statutory register can be treated as a reliable and independent source with anti-impersonation assurance. For an individual customer, it may support the identity-verification limb of Regulation 28. The guidance also permits use for company directors.[1]
That benefit is valuable and narrow. Regulation 28 separately addresses identification, verification, purpose and intended nature. It contains further duties for corporate customers, beneficial owners, persons acting for customers, risk-sensitive measures and ongoing monitoring.[2]
FinCrimeRadar assessmentA useful result creates risk when it is allowed to prove too much. The control response is to record its evidential boundary before making the wider CDD decision.
```

### 6.2 What changed, and what did not

```text
What changed, and what did not
EstablishedA clearer identity-evidence route
Within the stated scope, a certified and registered service can provide reliable and independent identity evidence for an individual.[1][2]

EstablishedThe structure of CDD remains
The firm still has to address purpose, risk, corporate facts, authority, ownership, beneficial ownership, enhanced measures and monitoring where they apply.[1][2]

EstablishedThe exact service matters
Registration is tied to named services and their roles, certificates and scope, not only to a provider brand.[5][6]

FinCrimeRadar assessmentOne response can contain several propositions
Identity, attributes, screening and wider risk conclusions need separate evidence states even when one vendor response carries them.
```

### 6.3 Settled versus unresolved

```text
Settled and unresolved
EstablishedSettled enough to use
- A certified and registered service may support the individual identity-verification proposition described in the February guidance.[1]
- That result does not complete every CDD duty.[1][2]
- The exact service, role and assurance matter more than provider brand.[5][6][7]

UnresolvedKeep qualified
- The guidance says an unregistered and uncertified service cannot reliably be deemed suitable under that guidance. This is not presented as a universal statutory ban.[1]
- A director result does not prove the corporate customer, authority, ownership, control or beneficial ownership.[1][2]
- Attribute outputs may be inside or outside certified scope.[6][8]
- Approved guidance has statutory relevance under Regulation 76, but this brief does not describe it as a safe harbour.[4]

Attribute Spillover
Every field in one response inherits the status of the identity result.
RiskAddress, PEP or sanctions outputs are assumed to be covered by identity-service certification because they appear in the same response.
SignalThe control record cannot map each output to a certified role, stated scope and source.
ResponseSeparate identity outcomes from attributes and screening, then evidence the status and scope of each output independently.
```

### 6.4 Proof boundary

```text
The proof boundary
An identity outcome answers a question about a natural person's identity at a stated confidence. An address attribute answers a different question. PEP and sanctions screening concern different propositions. Corporate identity, authority, ownership and control concern different subjects and evidence again.[2][8]
The boundary matters because certification attaches to specified services and roles. A firm using a certified identity component must not represent its whole onboarding process as certified.[7]
The Green Tick Halo
One successful check lights up the whole customer file.
RiskA valid identity outcome is treated as evidence that the relationship is low risk and CDD is complete.
SignalThe case status changes to complete when the vendor returns a pass, although purpose, risk or enhanced measures remain unresolved.
ResponseWrite the Proof Boundary Record, then make a separate decision on wider CDD completeness.
```

### 6.5 Decision horizon

```text
Decision Horizon
NowMap the evidence
- Inventory services and outputs.
- Match each to an exact register entry, role, certificate and framework version.
- Find where a pass closes unrelated propositions.

Next control cycleBuild the boundary into controls
- Add the six fields to policy, procurement, onboarding and QA.
- Define assurance by risk, not provider brand.
- Test files for subject and proposition leakage.

On changeReassess the record
- Respond to service, certificate and guidance changes.
- Revisit assurance when risk changes.
- Reopen purpose or ownership when facts change.
```

### 6.6 Operational implementation

```text
Operational implementation
Policy owners
Replace “use an approved provider” with conditions for subject, service, role, scope, assurance and date. State which proposition closes.

Procurement and assurance
Evaluate the service used, not only the provider. Preserve register and certificate facts and define change notification.

Onboarding and systems
Keep identity, attributes, screening, corporate facts, authority and risk as separate decision fields.

Reviewers and MLRO teams
Ask whether the proposition matches the evidence, then identify what remains open. Retain valid identity evidence when another proposition is inconsistent.

Records management
Retain enough information to reconstruct the evidence and decision. A vendor pass alone may not explain scope, assurance or residual duties.[3]

The FCA's 2026 CDD review said most reviewed firms had documented identity-verification procedures, but few gave staff enough practical detail. It separately said several firms distinguished standard CDD from EDD and most tailored CDD to customer risk. The FCA presented clear differentiation and risk-tailored CDD as examples of good practice.[9]
The Frozen Pass
A dated result is treated as permanently current.
RiskThe firm retains the original pass but does not define what would make its evidential boundary stale.
SignalThe record has no service, certificate, customer, risk or behavioural change trigger.
ResponseAdd a change trigger and reassess when the recorded service scope, customer facts or risk context changes.
```

### 6.7 Intelligence timeline

```text
Intelligence timeline
- 26 February 2026Approved MLR guidance
HM Treasury and DSIT published approved guidance for MLR compliance. It set the central boundary: certified and registered services can support identity verification, while wider CDD remains with the firm. Regulation 76 gives approved guidance relevance, but not a safe harbour.[1][4]

- June 2026Trust framework 1.0 finalised
The framework defines roles, rules and identity outcomes for natural persons and attributes.[7]

- 20 August 2026Identity and attributes clarified
OfDIA distinguished confidence selection and identity outcomes from additional attributes and screening.[8]

- 2 September 2026Certification against 1.0 goes live
The certification scheme table records scheme 1.0.1 as live from 2 September 2026. It also records Gamma scheme 0.4.4 as live from 1 July 2025 with an expiry date of 1 December 2028.[7]
```

### 6.8 Intelligence status

```text
Intelligence status
A certified and registered digital verification service may support the identity-verification proposition described in the February 2026 government guidance. The regulated firm retains the wider CDD duties and remains responsible for the conclusion.[1][2]
Status of this brief: The statutory and government-source boundary is established. The Proof Boundary Record and five control patterns are FinCrimeRadar assessments. Statements about unregistered services, additional attributes, directors and the significance of approved guidance remain qualified.
```

## 7. Scenarios and graded options (verbatim from the page)

CLAUDE.md section 10 requires each scenario and feedback string to separate Source, Application and Recommendation. The reviewer should say where any grade or reasoning states an inference as though the authority said it, and whether each option graded "best", "caution" or "weak" is fairly graded.

### Scenario 1 (verbatim page text, including option grading and Source / Application / Recommendation reasoning)

```text
Scenario 1The verified customer with an unexplained relationship
An individual customer returns a valid result from a certified and registered service at an assurance selected for the initial risk. The declared business purpose is incomplete and the first funding pattern conflicts with expected activity.
- Identity result valid
- Purpose incomplete
- Funding pattern inconsistent
- Relationship risk unresolved
What should the analyst do?
Complete CDD because identity passed.
Reject the identity result and restart verification.
Accept the identity proposition, keep purpose and risk open, and record the boundary.

Record decision
Source, Application and Action reasoning
SourceThe government guidance confines the benefit to identity verification. Regulation 28 separately addresses purpose, risk-sensitive measures and monitoring.[1][2]

ApplicationThe funding inconsistency does not by itself displace the identity evidence. It affects whether purpose and risk remain credible.

ActionPreserve the identity result. Resolve the purpose and funding inconsistency, reassess risk and apply EDD if required. Keep wider CDD open.

Counterfactual: If coherent purpose evidence is obtained and subsequent activity matches it, the relationship proposition may close. The original identity result does not acquire a wider scope.
```

Graded options as coded in the page (grade values are what the page awards):

| Value | Grade | Label | Option text |
| --- | --- | --- | --- |
| complete | weak |  | Complete CDD because identity passed. |
| restart | caution |  | Reject the identity result and restart verification. |
| boundary | best |  | Accept the identity proposition, keep purpose and risk open, and record the boundary. |

### Scenario 2 (verbatim page text, including option grading and Source / Application / Recommendation reasoning)

```text
Scenario 2The verified director of an unresolved company
A director completes a registered digital identity check. The customer is a company, signing authority is unclear, ownership is layered and a beneficial owner has not been independently established.
- Director identity result valid
- Corporate customer unresolved
- Authority unclear
- Beneficial owner not established
What can the analyst conclude?
The company and beneficial owner are verified because the director passed.
The director result is irrelevant because the customer is a company.
The director's identity is evidenced while corporate identity, authority, ownership, control and beneficial ownership remain separate.

Record decision
Source, Application and Action reasoning
SourceThe guidance permits use for company directors. Regulation 28 separately addresses corporate particulars, ownership, control, beneficial owners and authority to act.[1][2]

ApplicationThe result is relevant and bounded. It concerns one natural person, not every fact about the company or that person's relationship to it.

ActionRetain the director result in the correct subject record. Keep corporate identity, authority, ownership, control and beneficial ownership open.

Counterfactual: If the corporate and authority propositions are independently established, those fields may close because of that evidence, not because the director result changed scope.
```

Graded options as coded in the page (grade values are what the page awards):

| Value | Grade | Label | Option text |
| --- | --- | --- | --- |
| complete | weak |  | The company and beneficial owner are verified because the director passed. |
| irrelevant | caution |  | The director result is irrelevant because the customer is a company. |
| bounded | best |  | The director's identity is evidenced while corporate identity, authority, ownership, control and beneficial ownership remain separate. |

## 8. Knowledge check: questions, options and the answer the page marks correct

**1. A provider appears on the statutory register. What must the firm check next?**

- a) Nothing, because registration covers every service and output.
- b) The exact service, role, certificate, framework version and relevant scope used.  **[page marks this correct]**
- c) Only whether the contract says it supports AML.

**2. A certified identity response includes an address and sanctions result. What follows?**

- a) Every output is certified because it appears in one response.
- b) The identity result must be discarded because screening is separate.
- c) Each output must be mapped to its own role, scope and source before its status is stated.  **[page marks this correct]**

**3. A company director passes the identity check. Which conclusion is strongest?**

- a) The director's identity may be evidenced while company identity, authority, ownership, control and beneficial ownership remain separate.  **[page marks this correct]**
- b) The company and all beneficial owners are verified.
- c) The result has no relevance because the customer is not a natural person.

**4. Identity is valid but stated purpose conflicts with early activity. What should happen?**

- a) The identity result proves the activity is legitimate.
- b) Keep the identity evidence and investigate the separate purpose and risk inconsistency.  **[page marks this correct]**
- c) Delete the identity result and repeat the same check.

**5. Which record best supports later review?**

- a) Provider passed customer.
- b) A screenshot of the green tick only.
- c) The six proof-boundary fields, underlying evidence and wider CDD decision.  **[page marks this correct]**

## 9. Paste-ready reviewer prompt

Use the text between the lines as the prompt for a model that has not seen the drafting session, with this package and the page.

---
You are an independent legal and regulatory reviewer. Review the page `digital-identity-cdd-intelligence-brief.html` using this package. Open every primary source yourself from the official publisher (legislation.gov.uk, gov.uk, the statutory DVS register, the trust framework, OfDIA, the FCA) and do not rely on retrieval notes. For each ledger row in section 4 return: confirmed, confirmed with edit (give the exact edit), or rejected, with the passage or provision you relied on. For section 2 items 1 to 6, say whether the page overstates or understates the position. For section 6, list any sentence that reads as an authority statement but is FinCrimeRadar assessment. For sections 7 and 8, say whether each graded option and each marked-correct answer is fairly graded and whether a different option is arguable. State anything you could not open or verify. Do not soften findings. End with a verdict, PASS or HOLD, and the exact corrections required before approval.
---

## 10. Outcome record (blank, to be completed by the founder after a human review)

| Field | Value |
| --- | --- |
| Reviewer and tool | ChatGPT (independent of the Claude Code session), as reported by the founder |
| Review date | 30 December 2026 |
| Head SHA reviewed | `3460663c540c871f45451d1ea1cbc2c2b4416bf3` (PR #74) |
| Verdict (PASS or HOLD) | PASS (remediation review). Earlier verdict on main `a8c01f4`, same date: HOLD pending bounded corrections, preserved above |
| Unresolved findings | None reported |
| Corrections required before approval | None |

This PASS is an independent regulatory review outcome. It is not founder editorial approval, and none is recorded.
