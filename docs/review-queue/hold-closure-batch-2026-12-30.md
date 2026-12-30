# Hold closure batch, 30 December 2026

State assessed: `main` `33c8a08` (after PR 79). Eligibility validators unchanged. No eligibility flag, AdSense or catalogue change.

## What cannot be done inside Claude Code

A review outcome is produced by the reviewer, not by Claude Code. Claude Code cannot confirm a page after publication on a reviewer's behalf, supply a whole-page verdict, or turn a scoped PASS into a whole-page PASS. So the seven holds stay HOLD until the outcomes below are returned. This record prepares exactly what is outstanding, in one batch, so it can be run once.

## Review already on record (reviewer now named)

| Item | Record |
| --- | --- |
| Reviewer | ChatGPT, external AI reviewer, run by the founder outside Claude Code |
| Review date | 30 December 2026 (review time not supplied) |
| Reviewed SHA | `cad926f` (PR 76 head before the final bounded round) |
| Scope | Regulatory remediation scope of six pages: failure to prevent fraud essay, money mule case file, AML guide part 1, scam compound guide, information sharing guide, gambling white label guide |
| Outcome as reported by the founder | Essay and money mule case file: PASS on the reviewed corrections, not to be reopened. The other four: bounded corrections requested |
| Not established | A whole-page verdict on any of the six |

## Reconciliation of the final bounded corrections

The reviewer's bounded corrections were applied in `7f9b63c` and, for the information sharing and gambling founder wording, `8589575`. Visible text changed since `cad926f`: AML part 1 10 lines, AML part 2 2, PEP part 1 8, scam compound 12, information sharing 28, gambling 20. The essay and the money mule case file are unchanged since `cad926f` (empty diff).

| Requested correction | Where applied | Whose wording |
| --- | --- | --- |
| TA 2000 s21A(5A) three cumulative conditions | AML part 1 (page and ledger 007) | Requested content, Claude Code phrasing |
| Reg 35(9)(b) longer period only, documentation expectation from FG25/3 | AML part 1 callout and FAQ, ledger 003 and 023 | Same |
| Reg 35(3A) lower starting point, less extensive EDD without enhanced risk factors | AML part 1 callout, ledger 003 | Same |
| Rank guidance limited to UK positions | AML part 1, AML part 2, PEP part 1 | Same |
| Sync across AML part 2 and both PEP guides including quizzes | AML part 2 and PEP part 1 changed. PEP part 2 and part 3 contained no affected text | Same |
| SI 2026/621 reg 37 split commencement | AML part 1 callout, ledger 011 | Same, wording follows reg 1(5) |
| Remove the no-published-breakdown SAR claim | AML part 1 UKFIU callout | Same |
| Estimate cited by FATF, not FATF's own | Scam compound heading, hero, paragraph, source, quiz, ledger | Same |
| 189(2) versus 189(5), civil liability to the person concerned, 333A first limb origins | Information sharing page and ledger 005 and 023 | Same |
| LCCP 1.1.2 accountability and contract terms, dispute resolution and reasonable opinion, FSB distinction, 12 announcements, 12.1.1 and 12.1.2 cited | Gambling page, JS sources 8, 9, 11, 12, 13, ledger 008, 009, 011 | Same |

Genuinely outstanding review gap for rows 6 to 9: every changed line is Claude Code's wording of a correction the reviewer specified. The reviewer specified the substance and did not review this wording. The delta is therefore the only outstanding review surface. No full re-review is needed.

## One batch for the reviewer

Pages, all at `33c8a08` and live on fincrimeradar.org. Return a table with one row per item below, a verdict (PASS or HOLD), the scope the verdict covers (whole page or delta only), your review date, and any findings.

| # | Page | Ask |
| --- | --- | --- |
| 1 | /the-invisible-bank-guide.html | Post-publication confirmation. The page text is unchanged since the reviewed head `0951cba` (consent script, a navigation label, CSS sizes and date metadata only). Confirm the published page, state the date of your confirmation, and say whether it is a whole-page verdict |
| 4 | /failure-to-prevent-fraud-evidence-essay.html | Text identical to `cad926f`. Give a whole-page verdict, or say that your `cad926f` review was scoped to the remediation only |
| 5 | /money-mule-or-victim-case-file.html | Same. Also covers the interactive data evidence note |
| 6 | /aml-guide-part1.html | Delta below, plus /aml-guide-part2.html and /pep-guide-part1.html delta |
| 7 | /scam-compound-money-laundering-guide.html | Delta below |
| 8 | /financial-crime-information-sharing-guide.html | Delta below |
| 9 | /gambling-white-label-blind-spot-guide.html | Delta below |

Rule for the result: a scoped verdict is recorded as scoped. A page is only marked regulatory review approved when a whole-page verdict, or a scoped verdict that the founder explicitly accepts as sufficient, is returned and dated.

### Visible text delta since `cad926f` (removed lines start with a minus, added with a plus)

```
aml-guide-part1.html cad926f changed visible lines: 10
-The Money Laundering and Terrorist Financing Amendment Regulations 2026 (S.I. 2026/621) were made on 9 June 2026 and most of their provisions took effect on 30 June 2026, implementing the July 2025 reform decisions, including the high-value dealer cash thresh
+The Money Laundering and Terrorist Financing Amendment Regulations 2026 (S.I. 2026/621) were made on 9 June 2026 and most of their provisions took effect on 30 June 2026, implementing the July 2025 reform decisions, including the high-value dealer cash thresh
-Section 21A creates a failure to disclose offence where three conditions are all met. First, the person knows or suspects, or has reasonable grounds for knowing or suspecting, that another person has committed or attempted to commit one of the terrorist prope
+Section 21A creates a failure to disclose offence where three conditions are all met. First, the person knows or suspects, or has reasonable grounds for knowing or suspecting, that another person has committed or attempted to commit one of the terrorist prope
-The FCA's updated PEP guidance confirms that UK PEPs are generally lower risk than foreign PEPs. The FCA says firms should not treat non-executive board members of central government boards in the UK as PEPs unless they already meet the definition in another 
+The FCA's updated PEP guidance confirms that UK PEPs are generally lower risk than foreign PEPs. Regulation 35(3A) makes that the statutory starting point for domestic PEPs and, where no enhanced risk factors are present, requires less extensive enhanced due 
-The FCA's FG25/3 (July 2025) clarifies that UK PEPs are generally lower risk than foreign PEPs. Specifically: firms should not treat non-executive board members of central government boards in the UK as PEPs unless they already qualify in another capacity (fo
+The FCA's FG25/3 (July 2025) clarifies that UK PEPs are generally lower risk than foreign PEPs. Specifically: firms should not treat non-executive board members of central government boards in the UK as PEPs unless they already qualify in another capacity (fo
-The UK Financial Intelligence Unit (UKFIU) is a unit within the National Crime Agency (NCA) that receives, processes, and disseminates Suspicious Activity Reports (SARs). Most SARs from regulated firms reach the UKFIU electronically through the NCA's SAR Port
+The UK Financial Intelligence Unit (UKFIU) is a unit within the National Crime Agency (NCA) that receives, processes, and disseminates Suspicious Activity Reports (SARs). Most SARs from regulated firms reach the UKFIU electronically through the NCA's SAR Port
aml-guide-part2.html cad926f changed visible lines: 2
-The FCA's July 2025 guidance (FG25/3) confirms: non-executive board members of UK government departments are NOT PEPs; junior civil servants below senior grade are NOT PEPs; junior military officials are NOT PEPs. This addressed industry concerns that MPs' st
+The FCA's July 2025 guidance (FG25/3) says, for UK positions: firms should not treat non-executive board members of central government boards as PEPs unless they already meet the definition in another capacity; the Regulations exclude junior and mid-ranking o
pep-guide-part1.html cad926f changed visible lines: 8
-Non-executive board members of UK government departments ❌ No No executive power over public funds
-Junior civil servants (below senior grade) ❌ No Insufficient prominence/power
-Junior military officers ❌ No Not "senior" under MLR 2017
+Non-executive board members of UK central government boards ❌ No, unless they qualify in another capacity FG25/3 says they should not be treated as PEPs unless they already meet the definition in another capacity (for example a member of the House of Lords)
+Junior and mid-ranking UK officials (below Permanent or Deputy Permanent Secretary level) ❌ Not normally The Regulations exclude junior and mid-ranking officials; a firm that goes further in an exceptional case should record its rationale
+UK armed forces officers below Vice Admiral, Lieutenant General or Air Marshal equivalent rank ❌ Not normally For UK positions, FG25/3 treats only Permanent or Deputy Permanent Secretary equivalent ranks as in scope
-B) No: non-executive board members of UK government departments are not PEPs under FG25/3
+B) No: FG25/3 says non-executive board members of central government boards in the UK should not be treated as PEPs unless they already meet the definition in another capacity
scam-compound-money-laundering-guide.html cad926f changed visible lines: 12
-FATF global estimate, losses to scams across 2024 and 2025
+Estimate cited by FATF, losses to scams across 2024 and 2025
-FATF global estimate
-FATF's 1 July 2026 publication on the UK taking over the FATF Presidency reports an estimated global loss to scams of nearly USD 500 billion across 2024 and 2025. This guide attributes the figure to that FATF publication alone and presents it as FATF's estima
+Global estimate cited by FATF
+FATF's 1 July 2026 publication on the UK taking over the FATF Presidency cites an estimated global loss to scams of nearly USD 500 billion across 2024 and 2025, and links to the Global Anti-Scam Alliance. This guide attributes the figure to that FATF publicat
-Both are regional estimates, for different years and slightly different regional scope, and both are UNODC's own estimates as dated in its reports. They are carried forward from the 25 August 2026 review and were not re-checked against the UNODC reports in th
+Both are regional estimates, for different years and slightly different regional scope, and both are UNODC's own estimates as dated in its reports. They are carried forward from the 25 August 2026 review and were not re-checked against the UNODC reports in th
-[1] Global Financial Action Task Force, 1 July 2026, UK takes over Presidency of Financial Action Task Force (2026-2028) . fatf-gafi.org Official Reviewed 25 Aug 2026. Supports: nearly USD 500bn global scam-loss estimate for 2024-2025. This is the sole attrib
+[1] Global Financial Action Task Force, 1 July 2026, UK takes over Presidency of Financial Action Task Force (2026-2028) . fatf-gafi.org Official Reviewed 25 Aug 2026. Supports: nearly USD 500bn global scam-loss estimate for 2024-2025, cited by FATF with a li
-[8] SE Asia United Nations Office on Drugs and Crime, October 2024, Transnational Organized Crime and the Convergence of Cyber-Enabled Fraud, Underground Banking and Technological Innovation in Southeast Asia . unodc.org Official Reviewed 25 Aug 2026. Support
+[8] SE Asia United Nations Office on Drugs and Crime, October 2024, Transnational Organized Crime and the Convergence of Cyber-Enabled Fraud, Underground Banking and Technological Innovation in Southeast Asia . unodc.org Official Reviewed 25 Aug 2026. Support
financial-crime-information-sharing-guide.html cad926f changed visible lines: 28
-UK Evidence reviewed 4 October 2026 52 min read 2 worked scenarios, 4 outcomes
+UK Evidence reviewed 4 October 2026 54 min read 2 worked scenarios, 4 outcomes
-Does the law stop the firm being sued for breach of an obligation of confidence, or for civil liability to the customer, because it told another firm something? Sections 188 and 189 of the Economic Crime and Corporate Transparency Act 2023 (ECCTA) answer that
+Does the law stop the firm being sued for breach of an obligation of confidence, or for civil liability to the person the information concerns, because it told another firm something? Sections 188 and 189 of the Economic Crime and Corporate Transparency Act 2
-Could the disclosure reveal that a suspicious activity report has been made, or that an investigation is contemplated, in a way likely to prejudice that investigation? Section 333A of POCA creates the regulated-sector offence and sections 333B to 333D set out
-Source Established
-ECCTA sections 188(2) and 189(2) protect the disclosing firm against breach of any obligation of confidence it owes and against civil liability on its own part to the person to whom the disclosed information relates. They do not cover other liabilities, other
+Could the disclosure reveal that a suspicious activity report has been made, or that an investigation is contemplated, in a way likely to prejudice that investigation? Section 333A of POCA creates the regulated-sector offence and sections 333B to 333D set out
+Source Established
+ECCTA section 188(2) protects sender A in a direct disclosure, and section 189(2) protects sender A in an indirect disclosure to an intermediary, against breach of any obligation of confidence A owes and against civil liability on A's own part to the person t
-ECCTA direct sharing (section 188) Businesses in the regulated sector sharing information about a customer or former customer directly with another such business. The Explanatory Notes and the government guidance read the provision as covering AML-regulated f
-ECCTA indirect sharing (section 189) Sharing through an intermediary by deposit-taking bodies, electronic money institutions, payment institutions, cryptoasset exchange providers and custodian wallet providers, and by certain legal, accountancy, audit, tax an
+ECCTA direct sharing (section 188) Businesses in the regulated sector sharing information about a customer or former customer directly with another such business. The Explanatory Notes and the government guidance read the provision as covering AML-regulated f
+ECCTA indirect sharing (section 189) Sharing through an intermediary by deposit-taking bodies, electronic money institutions, payment institutions, cryptoasset exchange providers and custodian wallet providers, and by certain legal, accountancy, audit, tax an
-Section 333A of POCA is an offence where a person discloses that a disclosure under Part 7 has been made to a constable, an HMRC officer, a nominated officer or an NCA officer, the disclosure is likely to prejudice any investigation that might follow, and the
-Application FinCrimeRadar assessment
-The offence is about what the disclosure reveals, namely the SAR or the contemplated investigation, and its likely effect. It is not about every fact held on the customer. Many requests can be answered without any reference to a SAR. Where the honest answer w
+Section 333A(1) and (2) of POCA is an offence where a person discloses that the person or another has made a disclosure under Part 7 to a constable, an HMRC officer, a nominated officer or an authorised NCA officer, of information that came to the person who 
+Application FinCrimeRadar assessment
+The offence is about what the disclosure reveals, namely the SAR or the contemplated investigation, and its likely effect. It is not about every fact held on the customer. Many requests can be answered without any reference to a SAR. Where the honest answer w
-ECCTA sections 188(2) and 188(11) protect against breach of confidence and civil liability to the customer, and say nothing in the section requires or authorises a disclosure that would contravene the data protection legislation. [1] The ICO says recognised l
+ECCTA section 188(2) protects the sender against breach of confidence and against civil liability on the sender's part to the person the information relates to, and section 188(11) says nothing in the section requires or authorises a disclosure that would con
-What follows. ECCTA eligibility is unchanged, so question 1 has the same answer. The decision now turns on question 3. Eligibility under sections 188 and 189 does not by itself resolve whether a disclosure would reveal or imply the SAR, or prejudice an invest
+What follows. ECCTA eligibility is unchanged, so question 1 has the same answer. The decision now turns on question 3. Eligibility under sections 188 and 189 does not by itself resolve whether a disclosure would reveal or imply the SAR, or prejudice an invest
-ECCTA sections 188(2) and 189(2) protect against breach of an obligation of confidence and civil liability. [1] Section 333A of POCA makes it an offence to disclose that a SAR has been made, or that an investigation is contemplated or under way, where the dis
+ECCTA sections 188(2) and 189(2) protect the sender against breach of an obligation of confidence and against civil liability on the sender's part to the person the information relates to. [1] Section 333A of POCA makes it an offence to disclose that a SAR ha
-Section 333A(2) describes the matters whose disclosure is the offence, namely that a disclosure under Part 7 has been made to a constable, an HMRC officer, a nominated officer or an NCA officer. [11]
+Section 333A(2) describes the matters whose disclosure is the offence, namely that a disclosure under Part 7 has been made to a constable, an HMRC officer, a nominated officer or an authorised NCA officer, of information that came to the person who made it in
gambling-white-label-blind-spot-guide.html cad926f changed visible lines: 20
-This is why due diligence on a white-label partner has to work on two separate levels, not one. The obvious level is customer due diligence: checking the individuals and businesses that open accounts and move money through the partner's platform. The level th
+This is why this guide treats due diligence on a white-label partner as working on two separate levels, not one. The obvious level is customer due diligence: checking the individuals and businesses that open accounts and move money through the partner's platf
-The accountability rule is not the risk assessment, it is the Commission's code provision underneath it. LCCP provision 1.1.2 is a social responsibility code provision, and compliance with it is a condition of the licence. It makes licensees responsible for t
+The accountability rule is not the risk assessment, it is the Commission's code provision underneath it. LCCP provision 1.1.2 is a social responsibility code provision, and compliance with it is a condition of the licence. It makes licensees responsible for t
-The specific findings read as a checklist of what partner-level due diligence is supposed to catch [11] . UKGC cites ineffective customer interactions with, and source of funds checks on, a customer who displayed indicators of problem gambling and spent &poun
+The specific findings read as a checklist of what partner-level due diligence is supposed to catch [11] . UKGC cites ineffective customer interactions with, and source of funds checks on, a customer who displayed indicators of problem gambling and spent &poun
-Verified separately against UKGC's own full enforcement list rather than taken from any secondary report: the Commission recorded 12 operator level regulatory actions , fines and licence suspensions, between 1 July and 31 December 2025 alone, excluding indivi
+Verified separately against UKGC's own full enforcement list rather than taken from any secondary report: the Commission's enforcement list shows 12 operator-related enforcement announcements between 1 July and 31 December 2025 alone, which is not the same as
-4. Approximately how many operator level UKGC regulatory actions were recorded in the second half of 2025?
+4. Approximately how many operator-related enforcement announcements did UKGC's enforcement list show for the second half of 2025?
-No. It is 12 operator level regulatory actions of any kind recorded by UKGC in that six month window, not all of them AML related and none of them labelled a white-label failure specifically. It is offered as evidence of enforcement tempo across the sector ge
+No. It is 12 operator-related enforcement announcements of any kind on UKGC's list for that six month window, not 12 distinct regulatory actions, not all of them AML related and none of them labelled a white-label failure specifically. It is offered as eviden
-UKGC, full enforcement action list, used to independently count 12 operator level regulatory actions between 1 July and 31 December 2025, verified by reading the complete list rather than an index summary. gamblingcommission.gov.uk
-UKGC, Licence Conditions and Codes of Practice, social responsibility code provision 1.1.2, &quot;Responsibility for third parties, all licences&quot;; conditions 12.1.1 and 12.1.2 (anti-money laundering) are on the same site. gamblingcommission.gov.uk
+UKGC, full enforcement action list, used to independently count 12 operator-related enforcement announcements between 1 July and 31 December 2025, verified by reading the complete list rather than an index summary. gamblingcommission.gov.uk
+UKGC, Licence Conditions and Codes of Practice, social responsibility code provision 1.1.2, &quot;Responsibility for third parties, all licences&quot; gamblingcommission.gov.uk
+UKGC, Licence Conditions and Codes of Practice, condition 12.1.1, &quot;Anti-money laundering, prevention of money laundering and terrorist financing.&quot; gamblingcommission.gov.uk
+UKGC, Licence Conditions and Codes of Practice, condition 12.1.2, &quot;Anti-money laundering, measures for operators based in foreign jurisdictions.&quot; gamblingcommission.gov.uk
-The corrected H2 2025 figure. An earlier count of enforcement actions in the second half of 2025 was checked directly against UKGC's own full enforcement list rather than accepted from a secondary report, and against an index summary that itself first appeare
+The corrected H2 2025 figure. An earlier count of enforcement actions in the second half of 2025 was checked directly against UKGC's own full enforcement list rather than accepted from a secondary report, and against an index summary that itself first appeare

```

## Resolution recorded on 30 December 2026

The founder accepted the documented scoped ChatGPT outcomes as sufficient for regulatory approval, alongside the ledger evidence. Recorded accordingly:

- Rows 4 to 9: `regulatory_review_status = approved`. The scope of each review is unchanged: ChatGPT, 30 December 2026, reviewed SHA `cad926f`, remediation scope. Rows 6 to 9 changed afterwards in the reviewer's bounded round and that delta had no separate reviewer verdict. This is a founder acceptance of scoped outcomes. It is not a whole-page verification, and no whole-page claim is made for any page.
- The Invisible Bank: `date_reviewed = 2026-12-30`, recording the founder's post-publication confirmation of the published page, given after the text was verified unchanged since the reviewed head `0951cba`. The 20 December review history is preserved in the evidence and was not re-dated. The confirmation is the founder's, not a new independent AI review.
- Unchanged validators now report PASS for all ten pages. No eligibility flag was changed: `adsense_eligible` remains false for every page, and nothing is resubmitted to AdSense.
