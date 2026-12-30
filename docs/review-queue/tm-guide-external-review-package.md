# External review package: Transaction Monitoring guide

Page: `/tm-guide.html` (changes_required). Prepared 30 December 2026; section 2 and 3 regenerated on branch `content/regulatory-remediation-final` after `main` `eefea9c`.

Status: **PREPARED, NOT REVIEWED. No independent page-level review outcome is recorded here.** Only the founder records a reviewer name, date and verdict, and only from a review that was actually run outside the Claude Code session (ChatGPT or Codex, per CLAUDE.md section 7). Claude Code launched no review. Existing claim-level ledger notes are not page-level reviews and are not counted.

Ledger entries for this page: 15. Statuses: {'verified': 8, 'unverifiable-remove': 7}.

Claims that require this external review (CLAUDE.md section 7): which regulation applies to which entity or activity, statutory applicability, what an authority legally established, and any definition that determines a scenario outcome, as listed in section 2 and in the page text.

## 0. Known concerns for the reviewer

Register concern: industry statistics are labelled as estimates (7 retained-as-estimate ledger entries); the Canaccord consent order detail needs a recheck against the primary notice. Reviewer to check that every estimate is framed as an estimate on the page, that the FCA FCG 3.2.5A and section 166 statements match the Handbook text, and that no estimate is presented as a regulator finding.

Follow-up 30 December 2026 (second scoped review): the 594-alert tuning example no longer treats alerts without a SAR as false positives, and Alert 3 feedback no longer treats absence of onward movement as suspicious or escalation as automatic. Final remediation 30 December 2026 (ChatGPT scoped review verdict on this page: HOLD, High): SAR yield no longer equated with a false positive rate (quiz 2); unsupported industry statistics removed or labelled hypothetical, summary infographic regenerated; local councillor not treated as automatically a PEP (MLR 2017 reg 35(12)(a)); UAE and Hong Kong not labelled high risk by name; uncorroborated customer explanation no longer justifies closing alert 1; FCA FCG wording limited to recognising benefits of technology (the FCG page could not be re-read this session, wording is as verified 3 August 2026); Canaccord rewritten from the consent order text (penalty $80m, $5m suspended, $40m credited, $35m payable; at least 160 unfiled SARs; thousands of underlying suspicious transactions; trade surveillance report failures, falsified review records, CDD deficiencies). The five-year retention point in the review brief does not correspond to any statement in this page and nothing was added.

## 1. Reviewer prompt (paste-ready)

You are an independent regulatory and factual reviewer, separate from the author. Review the page text and ledger claims below. For every ledger claim, check the wording against the cited primary source and report PASS, PASS WITH REFINEMENT or FAIL, quoting the source wording where you disagree. Then check, with the page text: (1) regulatory applicability, scope, conditions and legal effect are stated precisely; (2) every scenario, quiz answer and feedback string separates what the source establishes, how the page applies it, and what it recommends; (3) no inference or recommendation is presented as the wording or mandatory conclusion of an authority; (4) enforcement actions are described as allegations, investigations or findings exactly as the source describes them; (5) statements about FinCrimeRadar's own sourcing or verification are accurate; (6) dated figures and designations are still current at the review date. Finish with an overall verdict, PASS or HOLD, and a numbered list of bounded corrections. Do not suggest changes beyond accuracy.

## 2. Ledger claims as recorded

| Ledger ID | Status | Claim text as recorded | Primary source | Verified on |
| --- | --- | --- | --- | --- |
| `tm-guide.canaccord-penalty.001` | verified | FinCEN Consent Order No. 2026-01 against Canaccord Genuity LLC (released 6 March 2026): FinCEN imposes a civil money penalty of $80 million, suspends $5 million pending compliance with the undertaking, and credits $20 million paid to the SEC and $20 million paid to FINRA, so $35 million is payable to the Treasury. FinCEN states that Canaccord willfully failed to implement and maintain an AML program, citing trade surveillance reports (poorly designed, calibrated or reviewed, with two compliance employees falsifying records to suggest reviews were completed), customer due diligence deficiencies and other SAR-related processes, and states that "based on preliminary results from a SAR Lookback, Canaccord failed to file at least 160 SARs" relating to dozens of OTC securities, involving underlying suspicious transactions that FinCEN "estimates to be in the thousands". The order does not attribute the failure to a single cause and is not a finding about rule-based monitoring in general. | In the Matter of Canaccord Genuity LLC (FinCEN (U.S. Department of the Treasury)) https://www.fincen.gov/news/enforcement-actions/matter-canaccord-genuity-llc | 2026-12-30 |
| `tm-guide.fca-fcg-3-2-5a.001` | verified | The FCA's Financial Crime Guide (FCG 3.2.5A, last updated 29 November 2024) recognises that rule-driven monitoring can be poorly calibrated for complex or high-volume payment flows, and names machine learning and AI-based tools as examples of "sophisticated technologies" that can help firms detect suspicious activity or triage existing alerts. The guide recognises potential benefits of such technology; it does not require a firm to use machine learning or AI and does not say that a rule-based system is inadequate for that reason alone. | Financial Crime Guide, FCG 3.2.5A (The use of transaction monitoring) (Financial Conduct Authority) https://handbook.fca.org.uk/handbook/fcg3/fcg3s2 | 2026-08-03 |
| `tm-guide.fincen-2024-nprm-status.001` | verified | FinCEN's original AML/CFT programme-effectiveness proposal, issued 3 July 2024, cited machine learning as a tool that can improve customer risk assessment and reduce false positives. That proposal was withdrawn and fully superseded by a new NPRM FinCEN issued on 7 April 2026 | Fact Sheet: Proposed Rule to Fundamentally Reform Financial Institution AML/CFT Programs (FinCEN (U.S. Department of the Treasury)) https://www.fincen.gov/system/files/2026-04/Program-NPRM-FactSheet.pdf | 2026-08-03 |
| `tm-guide.fca-section166-tm-review.001` | verified | The FCA can commission a skilled persons report under Section 166 of the Financial Services and Markets Act 2000 to independently assess a firm's transaction monitoring effectiveness | Enforcement Guide EG 3.3 (Reports by skilled persons (section 166)) / Supervision Manual SUP 5 (Financial Conduct Authority) https://www.handbook.fca.org.uk/handbook/EG/3/3.html | 2026-08-03 |
| `tm-guide.poca-2002-structuring.001` | verified | conduct of this kind can fall within the principal money laundering offences under sections 327 to 329 of POCA 2002 where the person knows or suspects the property is criminal property | Proceeds of Crime Act 2002, section 327 (legislation.gov.uk (UK Public General Acts)) https://www.legislation.gov.uk/ukpga/2002/29/section/327 | 2026-08-03 |
| `tm-guide.fp-rate-rule-based.001` | unverifiable-remove | Original, since-removed claim: The average rule-based TM system fires between 85-97% false positives |  ()  | 2026-12-30 |
| `tm-guide.fp-rate-ml-ai-comparative.001` | unverifiable-remove | Original, since-removed claim: Of 1,000 alerts generated in a typical rule-based TM system: 5% real risk / 95% noise (legacy), 25-40% real risk (ML-augmented), 60-70% real risk (AI-native). Source: Industry benchmarks, ACAMS survey data, vendor performance claims (independently validated figures vary) |  ()  | 2026-12-30 |
| `tm-guide.compliance-capacity-share.001` | unverifiable-remove | Original, since-removed claim: 30-40% Of compliance team capacity consumed by alert triage |  ()  | 2026-12-30 |
| `tm-guide.rule-inventory-size.001` | unverifiable-remove | Original, since-removed claim: Most banks run 200-500 rules simultaneously ... Firms with 300+ rules rarely review all of them annually |  ()  | 2026-12-30 |
| `tm-guide.ml-layer-fp-reduction.001` | unverifiable-remove | Original, since-removed claim: Typical false positive reduction: 30-50% |  ()  | 2026-12-30 |
| `tm-guide.llm-analyst-time-reduction.001` | unverifiable-remove | Original, since-removed claim: The firms testing this are reporting 60-70%+ reductions in analyst time per alert |  ()  | 2026-12-30 |
| `tm-guide.best-in-class-tp-rate.001` | unverifiable-remove | Original, since-removed claim: some best-in-class TM operations report 10-20%+ true positive rates |  ()  | 2026-12-30 |
| `tm-guide.crossguide-no-uk-fixed-cash-reporting-threshold.013` | verified | Cross-guide contradiction correction, confirmed against current live guide text: the UK has no fixed statutory cash reporting threshold comparable to the US's fixed $10,000 CTR threshold; the £10,000/£9,500 figures used in the structuring/smurfing typology card and TM rule-logic example are illustrative transaction-monitoring rule thresholds a firm might set internally, not a legal reporting line. UK suspicious activity reporting is suspicion-based under POCA 2002, not threshold-triggered. | Proceeds of Crime Act 2002, Part 7 (ss.327-340) (legislation.gov.uk) https://www.legislation.gov.uk/ukpga/2002/29/part/7 | 2026-08-22 |
| `tm-guide.daml-notice-period-seven-working-days.001` | verified | Filing a SAR does not by itself create a waiting period. Where a SAR requests a defence against money laundering to do an act that would otherwise be a prohibited act, section 335 of the Proceeds of Crime Act 2002 gives a notice period of seven working days starting with the first working day after the disclosure; the person is treated as having appropriate consent if no refusal notice is received within it, and a refusal notice starts a 31 day moratorium period on the day it is received, which a court can extend under section 336A by up to 186 days in total beyond that initial 31 days and which section 336C extends automatically for a limited further period only, within the 186-day overall limit. The UKFIU describes live DAML requests as those within the seven working day notice period. The UKFIU may close a request that lacks required elements or is not answered after a request for further information, and, if a defence is still required, a closed request must be resubmitted, restarting the statutory timeframe (NCA UKFIU Chapter 3, December 2025). A closed request is not consent and differs from a valid request that went unanswered; if a defence is still needed after a closure the request is resubmitted with the missing information. UKFIU closure guidance is procedural, not statute. Consent covers the act disclosed and does not override other legal restrictions (practical point). Section 336C detail (read 28 December 2026): s.336C(1) to (4) extend it only until the court determines the application or appeal, capped by s.336C(5) at 31 days beginning the day after the period would otherwise have ended; s.336C(6) to (8) add a conditional extension of up to five working days beginning the day the court refuses an extension application (to the earlier of its end or the bringing of an appeal); s.336C(9) applies the s.336A(7) 186-day overall limit to every extension under s.336C. | Proceeds of Crime Act 2002, section 335 (legislation.gov.uk) https://www.legislation.gov.uk/ukpga/2002/29/section/335 ; also: Suspicious Activity Reports (UKFIU guidance) https://www.nationalcrimeagency.gov.uk/what-we-do/crime-threats/money-laundering-and-illicit-finance/suspicious-activity-reports | 2026-12-29 |
| `tm-guide.mlr-2017-reg35-pep-definition.001` | verified | Under regulation 35(12)(a) of the Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, a politically exposed person is an individual entrusted with prominent public functions, other than as a middle-ranking or more junior official. Regulation 35(14) says individuals entrusted with prominent public functions include heads of state and government and ministers, members of parliament or similar legislative bodies, governing bodies of political parties, supreme and constitutional courts, courts of auditors and central bank boards, ambassadors and high-ranking armed forces officers, bodies of state-owned enterprises, and international organisation boards. A local councillor is not listed. The guide therefore does not treat a local councillor as automatically a PEP and tells the reader to assess status. | The Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 35 (legislation.gov.uk) https://www.legislation.gov.uk/uksi/2017/692/regulation/35 | 2026-12-30 |

## 3. Full page text as published

Knowledge Hub
Scenario Lab
KYB Lab
Start here →

☰

Knowledge Hub
Learn
About
KYB Lab
Start here →

Knowledge Hub
›
Fraud
›
Transaction Monitoring: From Rules to AI - The Practitioner's Deep Dive

⚡ Deep Dive · Transaction Monitoring

Transaction Monitoring:
From Rules to AI

A practitioner's guide to how TM systems actually work: the logic behind the rules, why alert queues fill with noise, how machine learning is rewriting the playbook, and what analysts actually do when the queue hits 400.

Written by Pratik Zanke

✍️ Pratik Zanke
📅 June 2026
⏱️ 20 min read
🎯 Practitioner-level

The Reality Check

The dirty secret nobody puts in the vendor deck

Transaction monitoring is, on paper, one of the most powerful tools in the financial crime compliance arsenal. In practice, at most firms, it spends most of its time generating noise.

Rule-based monitoring typically produces far more alerts than genuine suspicion, and most alerts are closed without a report. No verified market-wide benchmark exists for how many, and published figures vary with vendor, definition and method, so this guide does not rely on one. The practical cost is familiar to anyone who has worked a queue: much of the time goes on elaborate paperwork to confirm that a retired schoolteacher in Solihull did, in fact, make their usual monthly transfer to their daughter.

≥160

SARs FinCEN found Canaccord Genuity had failed to file, based on preliminary results of a lookback [1]

“thousands”

FinCEN's estimate of the underlying suspicious transactions in the same matter [1]

$80M

FinCEN civil money penalty on Canaccord Genuity, March 2026, for AML programme failures ($35M payable after suspended amounts and credits) [1]

And yet, get it wrong, let the real signals slip through, and the consequences are existential. FinCEN's consent order against Canaccord Genuity, issued in March 2026, found multiple programme deficiencies. They included trade surveillance reports that were poorly designed or not reviewed, with two compliance employees falsifying records of those reviews, together with customer due diligence and other SAR-related weaknesses. Based on preliminary results of a lookback, FinCEN found at least 160 SARs unfiled, relating to underlying suspicious transactions it estimates to be in the thousands [1]. The order does not trace the failure to one cause, and it is not a general finding about rule-based monitoring.

💡 The Central Tension
Transaction monitoring must be sensitive enough to catch criminals, specific enough not to drown analysts in noise, fast enough to be real-time, and explainable enough to satisfy regulators. Building something that does all four at once is genuinely hard. This guide explains how the industry has tried, and what the AI-era answer actually looks like.

Foundations

What transaction monitoring actually does

At its core, TM is a surveillance function. Every transaction your customers make passes through a detection engine that compares it against a library of scenarios: behavioural patterns associated with financial crime. When a transaction (or a pattern of transactions) matches a scenario beyond a defined threshold, it generates an alert for a human analyst to review.

The anatomy of a TM rule

Rules are the building blocks of every TM system. Each rule is essentially a hypothesis: "if a customer does X, it might mean Y." Here's what a real-world rule looks like under the hood:

-- RULE: High-frequency low-value structuring (smurfing indicator)

-- Typology: Customer splits large amount into multiple sub-threshold transactions

TRIGGER WHEN:

transaction_count >= 5 within 72 hours

AND each_amount £9,500 sub-threshold

AND total_amount >= £20,000 aggregate

AND transaction_type IN (CASH_IN, ATM, BRANCH)

EXCLUDE IF:

customer_risk_tier = LOW

AND historical_pattern_match = TRUE known behaviour

ALERT SCORE: HIGH (72)   → Route to Senior Analyst queue

Many firms run large rule inventories, each rule designed for a different typology; no verified count is available and sizes vary widely by firm. The problem: rules are static. They can't learn. And criminals have learned to live below them.

The four inputs every TM system uses

- Transaction data: amount, currency, channel, counterparty, timestamp, reference

- Customer profile: risk tier, business type, onboarding CDD, historical behaviour, PEP/sanctions status

- Peer group benchmarking: is this customer's behaviour unusual compared to similar profiles?

- External intelligence: typology reports from FATF, NCA, FCA; jurisdiction risk; sanctions list updates

📋 The FCA's Expectations (SYSC 6.3)
The FCA's Financial Crime Guide (FCG 3.2.5A, last updated 29 November 2024) recognises that rule-driven monitoring can be poorly calibrated for complex or high-volume payment flows, and names machine learning and AI-based tools as examples of "sophisticated technologies" that can help firms detect suspicious activity or triage existing alerts [2]. The guidance recognises the potential benefits of such technology. It does not require a firm to use machine learning or AI, and it does not say that a rule-based system is inadequate for that reason alone.

Inside the Engine Room

What happens when an alert fires

The alert is just the beginning. What happens next is a structured workflow that most compliance teams have quietly customised into something the textbooks wouldn't recognise. Here's the actual journey:

01

Alert generation
TM engine fires. Alert created with score, triggering rule ID, customer data snapshot, and transaction detail. Routed to queue based on risk score: high scores go to senior analysts, standard scores to L1 triage.

02

L1 Triage (the 30-second decision)
Analyst opens the alert. Reviews triggering transaction, customer risk profile, previous alert history, and account activity. The key question: is this consistent with what I know about this customer? Most alerts end here: closed as false positive with documented rationale.

03

L2 Investigation
Alert escalated because something didn't add up. Analyst builds a 360° picture: runs PEP/sanctions check, reviews linked accounts, maps counterparty network, checks open-source information, reviews any previous SARs. Usually a 2 to 4 hour process.

04a

Escalation to MLRO
If L2 finds credible grounds for suspicion, analyst prepares an internal escalation pack: summary of facts, timeline, risk indicators, and recommended action. MLRO reviews and decides: SAR or no SAR. If a SAR is filed and the firm needs a defence to carry out an act that would otherwise be a prohibited act, the SAR also requests that defence (a DAML), and the statutory notice period described at step 04b runs from the disclosure, not from this internal escalation. A SAR that does not request a defence does not start a notice period.

04b

SAR Filing
If MLRO agrees suspicion exists, a Suspicious Activity Report is filed with the NCA via the SAR Portal. Filing a SAR does not by itself create a waiting period. Only where the report requests a defence against money laundering (a DAML) to do something that would otherwise be a prohibited act does section 335 of the Proceeds of Crime Act 2002 apply [6]: the notice period is seven working days starting with the first working day after the disclosure, the firm is treated as having appropriate consent if no refusal notice arrives within it, and if a refusal notice does arrive a 31 day moratorium period starts on the day it is received (which a court can extend under section 336A, by up to 186 days in total beyond that initial 31 days, and which section 336C extends automatically for a limited further period only (up to 31 days while an extension application or appeal is undetermined, plus a conditional five working days if the court refuses the application), always within the 186-day overall limit). The UKFIU uses the same seven working day notice period for live DAML requests [7]. The UKFIU may also close a request that lacks required elements or is not answered after a request for further information, and if a defence is still required a closed request has to be resubmitted, which restarts the statutory timeframe [8]. A closed request is therefore not consent, and it is different from a valid request that simply went unanswered, where deemed consent follows the notice period. If a defence is still needed after a closure, resubmit with the missing information. Consent covers the act specified in the disclosure and does not override other legal restrictions (our practical point). Full audit trail maintained for 5 years minimum.

05

Feedback loop (the step most firms skip)
Alert outcome is fed back into the TM system. Was this a true positive? Did it lead to a SAR? This data should drive rule tuning: adjusting thresholds, refining exclusion logic, retiring dead rules. Without this loop, TM programmes degrade over time.

Typology Spotlight

The financial crime patterns TM systems are hunting

TM rules are only as good as the typologies they're built to detect. Each card below shows a real typology, the red flags that appear in transaction data, and the rule logic that catches it, or tries to.

🏦 Structuring
🔄 Layering
🫏 Mule Networks
🚢 Trade-Based ML
₿ Crypto

Structuring (Smurfing)

Breaking up large sums into multiple deposits, each kept below a firm's own transaction monitoring threshold, to avoid triggering an alert. The UK has no fixed statutory cash reporting threshold the way the US does; the £10,000/£9,500 figures below are illustrative TM rule thresholds a firm might set, not a legal reporting line.

- Multiple cash deposits just below the firm's monitoring threshold across consecutive days

- Same customer uses different branches or ATMs to deposit

- Deposit pattern inconsistent with stated business activity

- Funds consolidated rapidly after series of sub-threshold deposits

Rule Logic
IF sum(deposits, 72h) ≥ £20,000 AND count(deposits, 72h) ≥ 4 AND max(single_deposit) < £9,500 → ALERT

🔴 High Detection Difficulty: Easily mimicked by legitimate salary splits

Layering via Rapid Fund Movement

Passing funds through chains of accounts to obscure the trail between placement and integration

- Funds received and transferred out within hours, leaving near-zero balance

- Multiple hops across different banks, jurisdictions, or currency conversions

- Counterparties in high-risk jurisdictions with no apparent business reason

- Round-figure transfers: £50,000 → £49,800 → £49,600 (fee deduction pattern)

Rule Logic
IF (outbound / inbound ratio) > 0.85 AND velocity ≤ 24h AND counterparty_country IN (high_risk_list) → ALERT

🟡 Medium Detection Difficulty: Harder at volume, good at catching intermediary accounts

Money Mule Networks

Using third-party accounts (often unwitting or recruited victims) to receive and forward funds, adding a layer of deniability

- Account dormant for months, then suddenly receives large inflow

- Inbound funds from multiple unrelated sources, immediately forwarded onward

- Customer profile inconsistent with transaction values (student/unemployed receiving £40k)

- Same device fingerprint or IP used across multiple accounts

Rule Logic
IF account_dormancy ≥ 90d AND sudden_inflow ≥ £5,000 AND outbound_within = 48h AND sender_count ≥ 3 → ALERT

🔴 High Detection Difficulty: network-level analysis is usually needed, which single-account rules struggle to express

Trade-Based Money Laundering

Manipulating international trade invoices to move value across borders under the guise of legitimate commerce

- Invoice values significantly above or below market price for the stated goods

- Payments to counterparties in jurisdictions inconsistent with stated trade routes

- Multiple amendments to same trade document before payment

- Goods description vague, mismatched, or involving dual-use items

Rule Logic
IF trade_payment = TRUE AND counterparty_jurisdiction IN (high_risk) AND invoice_currency ≠ counterparty_currency AND amendment_count ≥ 2 → ALERT

🟢 Lower Volume: Hard to detect without trade finance data integration, but high-value when caught

Crypto-to-Fiat Laundering

Converting illicit cryptocurrency proceeds into clean fiat currency via exchanges, P2P platforms, or OTC desks

- Customer deposits funds sourced from crypto exchange with no prior relationship

- Rapid conversion and withdrawal: buy fiat, move out within hours

- Use of privacy coins (Monero, Zcash) or mixers prior to exchange deposit

- On-chain analysis shows funds passed through darknet market wallets

Rule Logic
IF source = CRYPTO_EXCHANGE AND withdrawal_within ≤ 6h AND on_chain_risk_score ≥ HIGH (via Chainalysis/Elliptic API) → ALERT

🔴 Fast-evolving: Chain-hopping and mixer use require on-chain analytics beyond standard TM

The Core Problem

Why rule-based systems are losing the arms race

Rule-based TM was fit for purpose in an era when financial crime was slower, simpler, and less global. That era is over. Here's the structural breakdown:

The false positive problem, with invented numbers

Three hypothetical queues of 1,000 alerts, with numbers invented to show what a change in alert precision would mean for analyst workload. They are not measurements and do not describe how any real system performs:

Hypothetical A: low-precision rule set5% real risk / 95% noise

50

950 false positives

Hypothetical B: same rules with a scoring layer32% real risk

320

680 false positives

Hypothetical C: further tuned65% real risk

650

350 false positives

Note: every figure in this graphic is hypothetical. No verified benchmark supports any of these splits, and a firm's actual figures depend on its rules, data and definition of a true positive.

The five structural failures

- Threshold rigidity: A rule that fires at £9,999 will not fire at £9,998. Criminals know this. They also know you know, but they do it anyway because compliance teams rarely adjust thresholds quickly.

- No memory: Each transaction is assessed in isolation unless the rule specifically looks at historical patterns. A criminal who spaces out suspicious activity over months can stay invisible.

- No context: A rule can't know that a spike in outbound transfers is because your customer just sold their house. Analysts have to figure that out manually.

- Typology lag: New crime methods emerge constantly. Building and validating a new rule takes weeks or months. By then, criminals have moved on.

- Tuning debt: Every rule that isn't regularly reviewed accumulates stale logic. Rules that are never reviewed accumulate stale logic. Dead rules generate false positives forever.

⚠️ The Regulatory Tipping Point
FinCEN's original AML/CFT programme-effectiveness proposal, issued 3 July 2024, cited machine learning as a tool that can improve customer risk assessment and reduce false positives. That proposal was withdrawn and fully superseded by a new NPRM FinCEN issued on 7 April 2026, which keeps the same emphasis on programme effectiveness and lists a bank's use of innovative tools such as AI as a factor examiners may weigh [3]. The FCA's Financial Crime Guide similarly recognises that rule-driven transaction monitoring can be poorly calibrated for complex payment flows [2]. Neither source requires a firm to use AI. A well-designed, calibrated and regularly reviewed rule set remains a legitimate approach, and the risk is in rules that are left uncalibrated or unreviewed.

The AI Revolution

How machine learning is rewriting the TM playbook

The shift from rules to AI isn't a single switch. It's a spectrum. Most firms are somewhere in the middle. Here's how the technology has evolved:

📋

Pre-2015

Static Rules Era

Firms ran 50 to 200 hand-coded rules. Alert volumes manageable. Financial crime simpler. Global payments slower. The rules kept up, mostly.

Largely obsolete for complex firms

📊

2015-2020

Statistical Scoring & Peer Grouping

Rules stayed, but firms added statistical baselines. Customers grouped by similar profiles. Transactions scored against peer-group norms rather than absolute thresholds. Some firms reported fewer false positives. Alert volumes rose as firms added more rules to catch more typologies.

Still widely deployed

🤖

2020-2024

Hybrid ML Augmentation

Machine learning models deployed above existing rule layers. Rules still generate alerts, but an ML model scores them, suppressing likely false positives before they hit analyst queues. Vendors and adopters report reductions in false positives, but results are implementation-specific and no independent benchmark is available. Regulatory explainability maintained because rules still drive alerts; ML is a filter.

Current best practice for mid-size firms

🧠

2024-Now

Behavioural AI & Network Detection

Models that learn individual customer behaviour baselines and flag deviations, without needing a rule. Graph neural networks that map relationships between accounts, counterparties, and beneficial owners to detect mule networks and layering structures invisible to single-account rules. Real-time scoring. Explainability built in via SHAP values.

Deployed at large banks and FinTechs

✨

Emerging

LLM-Assisted Investigation & Autonomous Triage

Large language models that can read an alert, pull contextual data, summarise the risk case, and draft a SAR narrative, leaving the analyst to approve rather than write from scratch. Autonomous L1 triage for lower-risk alerts, with full audit trail. Still nascent; regulatory acceptance varies. Some early adopters report reductions in analyst time per alert, but these are self-reported pilot results, not independently verified benchmarks.

Pilots underway at Tier 1 banks

What AI does that rules can't

Capability
Rule-Based
ML-Augmented
AI-Native

Detect known typologies
✓ Strong
✓ Strong
✓ Strong

Adapt to new crime patterns
✗ New rules need design and testing
~ Partial
~ Designed to adapt faster, if validated

Reduce false positives
✗ Often high alert volumes
~ A scoring layer can suppress some alerts
~ Aims to cut noise further; evidence is mostly vendor reported

Network / relationship analysis
✗ Single-account only
~ Limited
✓ Graph-level

Regulatory explainability
✓ Fully explainable
✓ Rules still visible
~ Requires SHAP/LIME

Implementation cost
✓ Low
~ Medium
✗ High

Handles real-time payments
✗ Batch typically
~ Partially
~ Designed for low-latency scoring

The table describes typical design characteristics, not measured performance. No false positive rates are given because no verified benchmark exists.

Interactive

Try it: The alert triage simulator

This is what an analyst sees. Three alerts, each with a customer profile and transaction pattern. You decide: close as false positive, request more information, or escalate. Then see how a seasoned analyst would call it.

Your score: 0 / 3

⚡ ALERT QUEUE: 3 pending

ALT-2026-00441 · Rule: HIGH_FREQ_CASH · Score: 74
HIGH RISK

Customer: Maria S., 67, retired teacher. Account 4 years old. Previously low activity.

Trigger: 5 cash deposits in 3 days totalling £18,400. Largest single: £4,100. All branch deposits, different locations.

Context note: Account notes show customer called in last week: "selling personal items after house clearance." Nothing on file corroborates this.

✓ Close: False Positive
📋 Request More Info
⬆ Escalate

ALT-2026-00442 · Rule: RAPID_OUTBOUND · Score: 68
HIGH RISK

Customer: Tech startup, incorporated 6 months ago. No transaction history prior to this month.

Trigger: £85,000 received from 3 different UK companies. £82,000 transferred out within 6 hours to accounts in the UAE and Hong Kong, with no apparent link to the company's stated business. Balance: £3,000.

Context note: No CDD notes on counterparties. The director is a local councillor; PEP status has not been assessed.

✓ Close: False Positive
📋 Request More Info
⬆ Escalate

ALT-2026-00443 · Rule: DORMANT_SPIKE · Score: 61
MEDIUM RISK

Customer: University student, 21. Account 2 years old, average monthly credit £800 (maintenance loan pattern).

Trigger: £6,200 received from 4 different individuals (varying amounts: £800, £1,400, £2,100, £1,900). No money transferred out yet.

Context note: Sender accounts are all personal current accounts. Student recently updated their address, moved back to home city.

✓ Close: False Positive
📋 Request More Info
⬆ Escalate

Best Practice

What a well-run TM programme actually looks like

Most published frameworks describe what firms should do. Very few describe what it looks like when they do it well. Here's the difference between a TM programme that works and one that just exists:

1. Rule inventory with documented rationale

Every rule has a written typology mapping, performance metrics (alert volume, true positive rate, false positive rate, SAR yield), and a review date. Rules that haven't generated a true positive in 18 months are challenged, not just retained.

2. Tiered analyst routing

Not all alerts go to the same queue. High-score complex alerts go to experienced analysts. Low-score routine alerts go to L1 triage with structured decision aids. This preserves experienced analyst capacity for the cases that need it.

3. Tuning cycles, not tuning panic

Threshold adjustments happen on a documented cycle, quarterly or after significant product changes, not reactively when an examiner asks why alert volume has risen sharply. Every tuning decision has a rationale memo.

4. The feedback loop is closed

SAR outcomes, case dispositions, and law enforcement feedback (where received) feed back into rule calibration. TM systems that don't learn from their own outputs degrade year on year.

5. TM is integrated with CDD

Customer risk scores aren't static. A TM alert that's closed as a false positive should still update the customer's behavioural profile. A pattern of false-positive alerts from the same customer may itself be a signal worth investigating.

✅ FCA Skilled Persons (Section 166) Reviews of TM Effectiveness
The FCA can commission a skilled persons report under Section 166 of the Financial Services and Markets Act 2000 to independently assess a firm's transaction monitoring [4]. In practice, such reviews commonly examine alert volume against SAR yield, time-to-close on escalated alerts, documentation quality, and evidence of rule tuning. A TM programme with a persistently high false positive rate and no documented tuning history is a regulatory liability.

A tuning decision, worked through

Everything in this subsection is illustrative: the rule, the volumes and the outcomes are invented to show the reasoning, and they are not benchmarks. Suppose a cash-structuring rule produced 600 alerts last quarter and 6 became SARs. The tempting move is to raise the aggregate threshold until volume falls to something the team can carry. That is the wrong first move, because it changes the rule without telling you what you would stop seeing.

- Step one, find out what the 6 had in common. If all six sat in a narrow band (say four or more deposits in 72 hours, each under the single-deposit ceiling), the band is a candidate for what the rule should focus on. That does not make the other 594 false positives: an alert that did not lead to a SAR may have been closed on review for good reasons, or may have been under-investigated, and the SAR count cannot tell you which. Review a sample of the 594 before treating them as noise. If the six were scattered, the rule is not obviously discriminating and the problem may be design, not threshold.

- Step two, test the change below the line. Before raising anything, run the proposed threshold against the historical alerts and also against a sample of transactions that would no longer alert. Read that sample. If you find even one that you would have wanted escalated, you have learned what the change costs. If you find none in a sample large enough to be credible for the volume, you have a defensible reason.

- Step three, write the memo before the change goes live. What was changed, what was tested, what was expected to be lost, who approved it, and when it will be re-examined. If the change is later questioned, the memo is the evidence that the decision was made deliberately.

- Step four, do not tune a rule to hide a data problem. If a large share of alerts come from one customer segment with a systematic explanation (payroll-run employers, for example), the cleaner answer is usually a segment-specific threshold or an exclusion with a documented rationale, not a global change that also blinds the rule for everyone else.

The same discipline applies in reverse. If a rule has never produced a true positive in 18 months, retiring it is a decision that needs the same memo as tightening it, because the absence of alerts can mean the typology is not present or can mean the rule cannot see it. Our recommendation is to keep a small, deliberately sensitive "challenger" version running in test mode alongside the production rule, so you can tell which it is. That is an operational judgement and not a regulatory requirement.

Test Your Knowledge

Knowledge check

1. A TM rule fires at transactions above £10,000 but a customer consistently deposits £9,800. What is this behaviour called?

a) Layering
b) Structuring (smurfing)
c) Integration
d) Threshold arbitrage, but not technically a typology

Answer: b) Structuring (smurfing). Breaking transactions into amounts below a firm's TM rule-trigger threshold is called structuring; the UK has no fixed statutory cash reporting threshold to structure against the way the US does, so it's the firm's own rule threshold being evaded, not a legal reporting line. It's a classic money laundering technique, and conduct of this kind can fall within the principal money laundering offences under sections 327 to 329 of POCA 2002 where the person knows or suspects the property is criminal property [5]. Note that deliberately staying just below a known threshold is itself a red flag, good TM systems look for this pattern, not just the threshold breach.

2. Your TM system generates 1,000 alerts per month. 15 result in SARs. What is the SAR yield rate, and is this good?

a) 1.5%: this is excellent, the system is working well
b) 1.5%: a signal to examine, not proof the system is working well or badly
c) 15%: this suggests the system is well-tuned
d) 1.5%: so 98.5% of alerts were false positives

Answer: b). Fifteen SARs from 1,000 alerts is a 1.5% SAR yield. That does not establish that 98.5% of alerts were false positives. An alert can be a true positive (the activity really was unusual and was investigated) without ending in a SAR, one SAR can cover several alerts, and some alerts lead to other outcomes such as enhanced due diligence. Yield is one signal to read alongside alert-to-case conversion, SAR quality and what the rule is meant to detect. A persistently low or falling yield is a reasonable prompt to review the rule, but there is no verified benchmark in this guide to say what a good yield is.

3. Which of these is the biggest regulatory risk of using AI for TM alert disposition (closing alerts)?

a) AI is too expensive to justify for compliance use
b) AI might generate too many false positives
c) Unexplainable AI decisions may mean the firm can't demonstrate why a SAR was not filed
d) Regulators have banned AI for SAR decisions

Answer: c). The core regulatory risk is explainability. If an AI model closes an alert (deciding it's a false positive) and that customer later appears in a law enforcement investigation, the firm must be able to explain why the alert was not escalated. "The model said no" is not a defensible answer. This is why most firms deploy AI as a filter or scoring layer, humans still make the final call, especially on escalations. SHAP values and model documentation are the current best-practice approach.

Wrapping Up

The practitioner's honest verdict

Transaction monitoring is not a solved problem. It is a continuous calibration exercise between detection sensitivity, analyst capacity, and regulatory expectation, played against an adversary who is actively trying to stay invisible.

Rule-based systems built the foundations. They're auditable, explainable, and understood by examiners. They'll remain part of the picture for years. Our view is that, for firms processing complex or high-volume payment flows, rules alone are often not enough, though no regulator requires AI.

The firms doing this well aren't the ones who have replaced rules with AI. They're the ones who have built a feedback loop: rules that learn, thresholds that move, analysts who spend their time on genuine risk rather than noise, and a clear audit trail that tells regulators a coherent story.

That's the standard. Most firms aren't there yet. The ones who will get there fastest are the ones who understand that TM effectiveness is a design problem, not a headcount problem.

Quick Reference

Summary snapshot

The full guide in one image, for quick reference or sharing.

⬇️ Download summary

Verification

Sources

Each numbered claim above is checked against the specific source below it. Figures without a bracketed number are industry estimates or illustrative examples rather than verified facts; the surrounding text says which.

- FinCEN, In the Matter of Canaccord Genuity LLC, Consent Order No. 2026-01, 6 March 2026 (civil money penalty of $80 million, $5 million suspended and $40 million credited against payments to the SEC and FINRA, $35 million payable to the Treasury; Statement of Facts on the programme deficiencies, trade surveillance reports and the SAR Lookback), read from the PDF on 30 December 2026. fincen.gov/news/enforcement-actions/matter-canaccord-genuity-llc

- Financial Conduct Authority, Financial Crime Guide, FCG 3.2.5A ("The use of transaction monitoring"), last updated 29 November 2024. handbook.fca.org.uk/handbook/fcg3/fcg3s2

- FinCEN, Fact Sheet: Proposed Rule to Fundamentally Reform Financial Institution AML/CFT Programs, 7 April 2026 (confirms withdrawal and supersession of the 3 July 2024 NPRM). fincen.gov/system/files/2026-04/Program-NPRM-FactSheet.pdf

- Financial Conduct Authority, Enforcement Guide EG 3.3 ("Reports by skilled persons (section 166)") and Supervision Manual SUP 5. handbook.fca.org.uk/handbook/EG/3/3.html

- Proceeds of Crime Act 2002, sections 327 to 329 (the concealing, arrangements, and possession money laundering offences). legislation.gov.uk/ukpga/2002/29/section/327

- Proceeds of Crime Act 2002, section 335 (appropriate consent, notice period and moratorium period), and sections 336A and 336C (court extension and automatic extension of the moratorium period). legislation.gov.uk/ukpga/2002/29/section/335

- National Crime Agency, Suspicious Activity Reports (UKFIU guidance on the SAR Portal, DAML notice period and moratorium), read 6 December 2026. nationalcrimeagency.gov.uk/.../suspicious-activity-reports

- National Crime Agency, UKFIU SARs Best Practice Guidance, Chapter 3: Understanding DAMLs and DATFs (December 2025, version 1.1), section on closure of a defence request, read 28 December 2026. UKFIU procedural guidance, not statute. nationalcrimeagency.gov.uk/.../776-ukfiu-chapter-3-understanding-damls-and-datfs

- Money Laundering, Terrorist Financing and Transfer of Funds (Information on the Payer) Regulations 2017, regulation 35(12) and (14) (meaning of politically exposed person; prominent public functions other than middle-ranking or more junior officials). legislation.gov.uk/uksi/2017/692/regulation/35

Continue Reading

Related topics

- Tuning Screening Algorithms, the same threshold and tuning-debt problem for name matching that this guide covers for transaction rules.

- Money Mule Networks, what the instant-payment velocity signal actually looks like in a real case.

- The Screening Alert Survival Guide, the same alert-fatigue and false-positive problem from the sanctions and PEP screening side.

- Financial Crime Control Testing, how to test whether a monitoring control covers its intended population and works, before relying on its output.

In this guide

The dirty secret
What TM actually does
The alert lifecycle
Typology spotlight
Why rules are losing
The AI evolution
Alert triage simulator
What good looks like
Knowledge check
Practitioner's verdict
Summary snapshot
Sources
Related topics

Related Guides

SAR Complete Guide Part 1 →
PEP Screening Handbook →
UK AML Legal Framework →
Alert Survival Guide →

Read next

The SAR Complete Guide: writing SARs that the NCA actually uses

SAR Guide Part 1 →

Free financial crime intelligence. Built by a compliance practitioner for compliance professionals, students, and anyone who thinks the best AML knowledge should not live behind a paywall.

LinkedIn

GitHub

Compliance digest by email

Subscribe to receive regulatory updates and new guides by email. We use your email address only to send you these updates. Unsubscribe at any time. See our Privacy Policy.

Subscribe

Almost done. Check your inbox and click the confirmation link to finish subscribing.

Platform

Knowledge Hub
Learn

Key Guides

UK AML Compliance
PEP Screening Handbook
SAR Complete Guide
FATF 40 Recommendations
Transaction Monitoring

Sources

FCA, NCA, BBC, OCCRP
HM Treasury, FATF

Company

About
Contact
Editorial Standards
Methodology
Privacy Policy
Privacy and cookie settings
Analytics preferences
Terms of Service
Source code
Supporters
Sponsor

© 2026 FinCrimeRadar Ltd. Source code under the MIT Licence; articles, guides and branding all rights reserved. Built by Pratik Zanke, Financial Crime Specialist. For educational purposes only. Not legal advice.

FinCrimeRadar Ltd · Registered in England and Wales · Company number 17324449 · Registered office: 128 City Road, London, EC1V 2NX

## 4. Outcome record (blank, to be completed by the founder after a human review)

| Field | Value |
| --- | --- |
| Reviewer and tool | |
| Review date | |
| Head SHA reviewed | |
| Verdict (PASS or HOLD) | |
| Unresolved findings | |
| Corrections required before approval | |

Until this table is completed, the page has no recorded independent page-level review outcome and `regulatory_review_status` stays `changes_required`.
