# External review package: Why Stablecoins Are a Compliance Priority

Page: `/why-stablecoins-compliance-priority-guide.html` (changes_required). Prepared 30 December 2026; section 2 and 3 regenerated on branch `content/regulatory-remediation-final` after `main` `eefea9c`.

Status: **PREPARED, NOT REVIEWED. No independent page-level review outcome is recorded here.** Only the founder records a reviewer name, date and verdict, and only from a review that was actually run outside the Claude Code session (ChatGPT or Codex, per CLAUDE.md section 7). Claude Code launched no review. Existing claim-level ledger notes are not page-level reviews and are not counted.

Ledger entries for this page: 9. Statuses: {'verified': 6, 'unverifiable-remove': 2, 'retained-as-estimate': 1}.

Claims that require this external review (CLAUDE.md section 7): which regulation applies to which entity or activity, statutory applicability, what an authority legally established, and any definition that determines a scenario outcome, as listed in section 2 and in the page text.

## 0. Known concerns for the reviewer

Register concern: the Bank of England position moved on 15 December 2026 and the page was updated in PR 68. Changed on 30 December 2026: a sentence, reworded the same day to say the new federal GENIUS Act framework is not yet effective, citing the FDIC final rule (source-11, new ledger claim `why-stablecoins-compliance-priority-guide.genius-act-effective-date-fdic.001`), which is new and unreviewed. Two vendor figures (Chainalysis, TRM Labs) and aggregator market-cap figures are analytics-provider estimates, not regulator findings. Reviewer to check the Bank of England statements against the policy statement, and that vendor figures are framed as estimates.

Final remediation 30 December 2026 (ChatGPT scoped review verdict on this page: CONDITIONAL PASS, minor refinements): market capitalisation no longer described as the legitimate market's size; historical analytics figures described as dated, attributed estimates; Guide 4 summary row aligned with the revised A7A5 guide. Main regulatory conclusions unchanged.

## 1. Reviewer prompt (paste-ready)

You are an independent regulatory and factual reviewer, separate from the author. Review the page text and ledger claims below. For every ledger claim, check the wording against the cited primary source and report PASS, PASS WITH REFINEMENT or FAIL, quoting the source wording where you disagree. Then check, with the page text: (1) regulatory applicability, scope, conditions and legal effect are stated precisely; (2) every scenario, quiz answer and feedback string separates what the source establishes, how the page applies it, and what it recommends; (3) no inference or recommendation is presented as the wording or mandatory conclusion of an authority; (4) enforcement actions are described as allegations, investigations or findings exactly as the source describes them; (5) statements about FinCrimeRadar's own sourcing or verification are accurate; (6) dated figures and designations are still current at the review date. Finish with an overall verdict, PASS or HOLD, and a numbered list of bounded corrections. Do not suggest changes beyond accuracy.

## 2. Ledger claims as recorded

| Ledger ID | Status | Claim text as recorded | Primary source | Verified on |
| --- | --- | --- | --- | --- |
| `stablecoin-series-guide-0.chainalysis-84pct-illicit-share.001` | verified | Chainalysis's 2026 Crypto Crime Report (full calendar-year 2025 data) reports that stablecoins accounted for 84% of illicit transaction volume. This is a different report and figure from the 2025 report, which gave 63% for 2024. | 2026 Crypto Crime Report Introduction (Chainalysis) https://www.chainalysis.com/blog/2026-crypto-crime-report-introduction/ | 2026-08-29 |
| `stablecoin-series-guide-0.trm-141bn-illicit-stablecoin-receipts.001` | verified | TRM Labs reports approximately $141bn received by illicit entities via stablecoins in 2025, of which $72bn relates to A7A5. The A7A5 figure is a subset of the total, so the two are not additive. | Stablecoins at Scale: Broad Adoption and Highly Concentrated Illicit Networks (TRM Labs) https://www.trmlabs.com/resources/blog/stablecoins-at-scale-broad-adoption-and-highly-concentrated-illicit-networks | 2026-08-29 |
| `stablecoin-series-guide-0.market-cap-300bn-mid2025.001` | unverifiable-remove | Superseded, not for publication: the claim that stablecoin market capitalisation exceeded $300bn in mid-2025 was not supported. See stablecoin-series-guide-0.market-cap-304-573bn-2026-08-30.001 for the replacement figure. |  ()  | 2026-08-29 |
| `stablecoin-series-guide-0.circulating-count-250plus.001` | unverifiable-remove | Superseded, not for publication: no primary source was found for a count of 250 or more circulating stablecoins in mid-2025, so the figure is not used as a headline metric. |  ()  | 2026-08-29 |
| `stablecoin-series-guide-0.market-cap-304-573bn-2026-08-30.001` | verified | Combined stablecoin market capitalisation was $304.573bn per DefiLlama's Total Stablecoins Market Cap, retrieved 2026-08-30, an aggregate across all stablecoin mechanisms. It replaces the earlier unsupported mid-2025 claim. | DefiLlama, Total Stablecoins Market Cap (DefiLlama) https://defillama.com/stablecoins | 2026-08-30 |
| `why-stablecoins-compliance-priority-guide.market-cap-recheck-2026-12-06.001` | retained-as-estimate | Dated snapshot, retained as an estimate: DefiLlama's stablecoins API (stablecoins.llama.fi/stablecoins?includePrices=true) re-run directly on 28 December 2026 at about 19:26 UTC listed 491 stablecoin assets of all peg types, of which 369 were USD-pegged and 368 of those had a positive circulating USD-pegged supply. Summing circulating USD value gave $280.323bn on a nominal basis and $280.040bn price adjusted (the page states $280.3bn and about $280bn). DefiLlama's chart-data series gave $279.545bn of USD-pegged circulating stablecoins for 28 December 2026 (00:00 UTC point). CoinGecko's stablecoins category showed a market capitalisation of $277.07bn at 19:23 UTC the same day, an independent aggregator with its own scope, used only to check the order of magnitude (within about 1.2% of DefiLlama's sum). The earlier 6 December 2026 figures ($279.717bn nominal, $278.110bn price adjusted, as reported by the independent review) came from the independent review and were not reproducible after the fact because the dataset is live; they are retained as history only. A live aggregate whose methodology (asset inclusion, peg handling, price adjustment) is each provider's own and not an official statistic. The earlier $304.573bn (30 August 2026) and about $311bn (same-day API re-check) figures are no longer current. | DefiLlama stablecoins API (DefiLlama) https://stablecoins.llama.fi/stablecoins?includePrices=true | 2026-12-28 |
| `why-stablecoins-compliance-priority-guide.boe-ps-40bn-initial-issuance-guardrail-statutory-trust.001` | verified | The Bank of England final policy statement of 15 December 2026 sets an initial maximum issuance of 40 billion pounds per systemic stablecoin as a temporary guardrail, requires backing assets to be held in a statutory trust whose arrangements depend on the Government legislating to confer powers on the Bank, and says the Code of Practice will be formally made only once the enabling powers are in force. | Bank of England, Policy Statement, Sterling-denominated systemic stablecoins (Bank of England) https://www.bankofengland.co.uk/paper/2026/ps/sterling-denominated-systemic-stablecoin | 2026-12-29 |
| `why-stablecoins-compliance-priority-guide.boe-fca-joint-hmt-recognition-does-not-fetter-fca.001` | verified | The Bank of England and FCA joint approach document of 30 June 2026 states that HM Treasury recognition of a firm as a systemic stablecoin issuer does not fetter the FCA statutory obligation to consider the application for Part 4A permissions, including rejecting it. The Bank says the authorities intend to finalise the joint approach in 2027, so this is the consultation-stage joint document. | Bank of England and FCA, approach to joint regulation of systemic stablecoin issuers (Bank of England and Financial Conduct Authority) https://www.bankofengland.co.uk/paper/2026/boe-and-fcas-approach-to-joint-regulation-of-systemic-stablecoin-issuers | 2026-12-29 |
| `why-stablecoins-compliance-priority-guide.genius-act-effective-date-fdic.001` | verified | The FDIC's final rule of 14 December 2026 (91 FR 82356, document 2026-25361) states that the GENIUS Act was enacted on 18 July 2025 and will become effective on 18 January 2027, and the final rule is itself effective on 18 January 2027. | FDIC, Approval Requirements for Issuance of Payment Stablecoins by Subsidiaries of FDIC-Supervised Insured Depository Institutions and GENIUS Act Requirements and Standards for FDIC-Supervised Permitted Payment Stablecoin Issuers and Insured Depository Institutions (Final Rule), 91 FR 82356 (Federal Register) https://www.federalregister.gov/documents/2026/12/14/2026-25361/approval-requirements-for-issuance-of-payment-stablecoins-by-subsidiaries-of-fdic-supervised-insured | 2026-12-30 |

## 3. Full page text as published

Skip to content
This guide's content works without JavaScript. The site footer at the bottom of the page requires JavaScript to load.

Knowledge Hub
Scenario Lab
KYB Lab
Start here →

☰

Knowledge Hub
Scenario Lab
About
KYB Lab
Start here →

Knowledge Hub
›
Crypto
›
Why Stablecoins Became a Compliance Priority

🧭 Stablecoin Series · Start Here

Why Stablecoins Became
a Compliance Priority

Two things are true about stablecoins at the same time, and most coverage picks one and ignores the other: they're becoming regulated money infrastructure, with real capital, safeguarding, and licensing regimes attached, and they're becoming major illicit-finance infrastructure, at a scale the numbers below make concrete. This guide is the entry point to a six-guide series built to hold both facts at once, all six guides now published.

Written by Pratik Zanke

⏱ 20 min read
🔎 Interactive
🎓 Practitioner Level
📋 2 Scenarios

This is the Stablecoin Series hub. It was drafted last, after the other four guides were written, corrected, and reviewed, specifically so every figure and cross-reference here could be checked against what those guides actually say, not what they were planned to say. It's published first because that's where a new reader should start. Guide 1, covering the FCA's non-systemic authorisation perimeter, was published later (17 September 2026) and is linked from the series map below; this hub was drafted before it and has not been re-checked line by line against its content.

Guide 0
Guide 3
Guide 2
Guide 4
Guide 5
Guide 1

The Thesis

Regulated infrastructure and illicit-finance infrastructure, simultaneously

It's tempting to read stablecoins as a technology story that regulators are now catching up to, or as a crime story that legitimate finance is now being dragged into. Neither framing survives contact with the actual material. The UK's Bank of England and FCA are building a genuine, detailed joint regulatory regime for systemic stablecoins. The Bank published its final policy on 15 December 2026, with capital requirements, planned statutory trusts and an initial £40 billion issuance guardrail 9. That regime is not yet fully in force: the Bank will formally make its Code of Practice only once the enabling powers are in force, the statutory trusts depend on legislation, and the Bank and FCA joint approach is due to be finalised in 2027 9. The new federal GENIUS Act framework is not yet effective: the FDIC's December 2026 final rule states that the GENIUS Act was enacted on 18 July 2025 and will become effective on 18 January 2027 11. In the same period, the same asset class has become the preferred settlement rail for a specific, well-documented category of illicit finance, to the point that one major analytics provider now attributes the large majority of measured illicit virtual-asset volume to it. Both of those sentences are true right now, about the same instruments, often the same specific tokens. That's the actual compliance priority, not a hypothetical future risk.

This series exists because "stablecoin risk" isn't one topic. It's licensing law, prudential regulation, blockchain forensics, sanctions law, and contract law, and a practitioner who only knows one of those five will misread cases that touch the others. Rather than one long guide trying to cover everything shallowly, the series applies one recurring analytical chain across five focused guides, each going deep on the part of the chain it's actually built for.

The recurring chain
Actor → Activity → Risk → Regulatory obligation → Control → Evidence → Escalation. Every guide in this series applies this same sequence: who's involved, what they're actually doing, what risk that creates, what obligation attaches to it, what control exists to manage it, what evidence establishes the facts, and what happens when a case escalates. No single guide covers every link equally; each one goes deepest on the one to three links its subject actually turns on. The series map below states, honestly, which links each guide is really built for.

Headline Figures

Three numbers, each measuring something different

Three figures anchor this series, each checked directly against its own primary source, each measuring a genuinely different thing. A fourth figure, a "250+ circulating stablecoins" count that appears widely in secondary coverage, was deliberately not included here: no defensible primary source for it survived direct checking, so it's dropped rather than repeated on the strength of how often it's cited elsewhere.

FigureWhat it measuresSource & dateRead this with

84%Share of measured illicit virtual-asset transaction volume attributed to stablecoins, full calendar-year 2025Chainalysis 2026 Crypto Crime Report, published 8 January 2026, updated 12 June 2026This is the 2026 report's FY2025 figure. The separate 2025 Crypto Crime Report reports 63% for FY2024, a different figure from a different year; don't cite one report's number under the other's name.

~$141bnValue received by illicit entities via stablecoins, full calendar-year 2025TRM Labs, "Stablecoins at Scale", published 17 February 2026Roughly $72bn of this total is the A7A5-specific subset already covered in Guide 4's own methodology section. Don't add the two figures together; the $72bn sits inside the $141bn, it doesn't sit alongside it.

~$280bnCombined market capitalisation of USD-pegged stablecoins, all backing mechanisms combined (fiat-backed, crypto-collateralised and algorithmic), as of a single retrievalDefiLlama, stablecoins API, retrieved 28 December 2026 (sum of listed assets: $280.3bn), cross-checked against CoinGecko's stablecoins category ($277.1bn the same afternoon)This is a live, constantly-updating aggregate, not a fixed figure; it will have moved, in either direction, by the time you're reading this. It's also an all-mechanism total, not a fiat-backed-only figure, don't cite it as if it measured USDT- and USDC-style issuers exclusively. Total circulating supply is not a measure of lawful activity, and it should not be read as the size of a "legitimate" market set against the illicit figures.

None of these three figures is directly comparable to either of the others, and that's worth stating plainly rather than leaving implicit: 84% is a share of a different, smaller universe (measured illicit volume); ~$141bn is an absolute dollar figure from a different provider using its own attribution methodology; ~$280bn measures the combined market capitalisation of USD-pegged stablecoins in circulation, which covers lawful and unlawful use alike and says nothing about how much of the activity is either. Citing any two of them in the same sentence as though they described one coherent picture is exactly the kind of imprecision Guide 4's own methodology section was built to guard against, applied here to the series' own headline numbers.

Series Map

What each guide actually covers, and where to go next

This table describes what each guide's own content actually is, checked directly against the shipped guides, not against how they were originally scoped before drafting and correction rounds sometimes shifted emphasis.

GuideWhat it actually coversStatusChain focus

Guide 1UK Stablecoin Regulation 2026: the statutory qualifying-stablecoin definition, who is treated as issuing and safeguarding one, the FCA's non-systemic authorisation perimeter, and a two-tier Stablecoin Due Diligence Framework checklist (a fixed list to work through by hand, not an interactive tool; this guide gives only the introductory version below).PublishedRegulatory obligation

Guide 2What changes once HM Treasury recognises a stablecoin arrangement as systemic: the three-band FCA-lead, overlapping FCA/Bank, and Bank-lead responsibility split, the £40bn issuance guardrail, multi-issuance risk, two-directional depeg mechanics, and a failure and resolution regime whose detail the Bank says is still to come in 2027.PublishedRegulatory obligation, Control, Risk

Guide 3The seven-stage lifecycle map showing exactly where regulated visibility into a stablecoin transfer disappears and reappears, four risk patterns built on it, transaction-monitoring indicators, a stablecoin SAR checklist, and a Travel Rule continuity map.PublishedActor, Activity, Risk

Guide 4A worked case study in getting the evidence right: four legitimate, non-additive volume figures for one sanctions-evasion network, and entity-by-entity sanctions status checked separately across OFAC, the UK, and the EU, including why a token's status differs from a person's designation: the token has no named-person entry on the OFAC or UK lists checked, Treasury describes it as blocked, and the EU separately subjects it to an instrument-level transaction ban.PublishedEvidence

Guide 5What "freezing a stablecoin" actually means: six technical mechanisms, three authority bases that trigger them, and one structural limit, worked through the Huione freeze and subsequent USDH response and a direct comparison of Circle's and Tether's own contractual freeze authority.PublishedControl, Regulatory obligation

If you came here with a specific question, that table is the fastest way to the right guide. A licensing or capital question about a systemic issuer belongs in Guide 2. A question about what an investigator can actually see once a stablecoin leaves an exchange belongs in Guide 3. A question about how to source and attribute sanctions-evasion figures correctly belongs in Guide 4. A question about what a specific freeze, seizure, or blacklisting action actually accomplished belongs in Guide 5.

🔢

Scenario 01 · Citing the series' own headline figures

The Single Number

The Single Number

⚖️
What do you do?Make the call

You're writing an internal briefing on stablecoin illicit-finance exposure. A colleague suggests opening with "stablecoins accounted for $141bn in crime last year, 84% of the total," treating the two figures as two halves of one finding.

AUse the sentence as written, both figures come from reputable analytics providers.
BCite each figure separately, naming its own provider, year, and what it actually measures, a dollar-value receipts figure from TRM Labs and a share-of-illicit-volume percentage from Chainalysis, and state plainly that they measure different things and aren't two parts of one number.
CAdd $72bn (the A7A5 subset from Guide 4) to the $141bn for a more complete total.
DDrop both figures entirely, since citing statistics accurately is too much effort for an internal briefing.

Introductory Framework

The Stablecoin Due Diligence Framework, introductory level

The fuller two-tier version of this framework, a fixed checklist rather than an interactive tool, is in Guide 1. What follows is the shorter introductory checklist: the questions worth asking about any stablecoin your firm is exposed to, before reaching for a specific guide's depth. It draws a question from each of Guides 2 to 5, not because the topics are interchangeable, but because a real due diligence exercise touches all four.

- Issuer and backing. Who is the legal entity behind this token, and what backs it, cash and short-term government debt, crypto collateral, an algorithmic mechanism, or something else? The series' analysis, and most of its guides, applies specifically to issuer-backed, fiat-referenced stablecoins; other designs need separate treatment.

- Regulatory status. Is the issuer authorised, recognised as systemic, both, or neither, under the regime that actually applies to it? Recognition and authorisation are legally independent decisions in the UK regime, per Guide 24, don't assume one implies the other.

- Topology. Is this the issuer's native token, or a bridged or wrapped representation on another chain? Guide 3's token-topology work5 exists because this single question changes almost every other answer, including whether a freeze request will actually work.

- Sanctions and evidence discipline. Is any entity in the token's ecosystem, issuer, exchange, associated individuals, subject to a sanctions designation, checked entity by entity against each relevant list, not inferred from one jurisdiction's finding to another's? Guide 4's methodology6 is the model for how to do this without overstating what's actually been established.

- Intervention capability. What contractual discretion do the issuer's terms reserve, and what separate legal-compulsion basis may require intervention? Guide 57 keeps those two bases distinct and shows the answer differs materially between issuers; don't assume parity without checking.

What this checklist doesn't do
It doesn't score, weight, or produce a risk rating, and it isn't a substitute for the specific depth each guide provides once one of these questions turns out to matter. Treat it as a starting filter, not a finished assessment.

🧭

Scenario 02 · Routing a question to the right guide

The Wrong Guide

The Wrong Guide

⚖️
What do you do?Make the call

A colleague asks: "If HM Treasury has already recognised a stablecoin arrangement as systemic, doesn't that mean the FCA has to approve the issuer's authorisation application?" They assume the answer sits in the FCA-perimeter guide (Guide 1), since that's the licensing one. The primary source for the answer is the Bank and FCA joint approach document 10.

AAgree, and send the colleague to Guide 1, the FCA-perimeter guide, since that's the licensing one.
BPoint to Guide 2, which is already published and answers this directly: the Bank and FCA's own joint approach document states that HMT recognition "does not fetter the FCA's statutory obligation to consider the application for Part 4A permissions, including rejecting the application." Recognition and authorisation are legally independent; one doesn't guarantee the other.
CPoint to Guide 4, since it covers sanctions and regulatory designations generally.
DPoint to Guide 5, since freezing and authorisation are both regulatory interventions.

Four Patterns

Four patterns, four cards

🔢
The Single Number

Two accurate figures from two different providers aren't automatically one combined finding.

Risk
A share-of-volume percentage and a dollar-value figure get quoted together as if additive.

Signal
Different providers, different metrics, different measured universes.

Response
Name the provider, year, and metric every time a figure is cited.

🧭
The Wrong Guide

Assuming a question belongs to the guide with the closest-sounding title, instead of the one that actually answers it.

Risk
A licensing question gets sent to the licensing-titled guide when another published guide already answers it.

Signal
The question's real subject and the guide's title-level topic don't quite match.

Response
Check the series map's "what it actually covers" column, not the guide title alone.

📋
The Retrofitted Rulebook

Assuming generic crypto or payments rules answer a question a stablecoin-specific regime already answers differently.

Risk
General crypto guidance gets applied where a specific joint regime actually governs.

Signal
The question concerns backing assets, capital, safeguarding, or redemption for a systemic issuer specifically.

Response
Check whether a stablecoin-specific rule displaces the general one before applying either.

📸
The Static Snapshot

Treating a still-evolving framework as settled because it's detailed enough to sound final.

Risk
Draft rules, proposed regulations, or consultation-stage text get cited as though already in force.

Signal
The Bank's Code of Practice (final text published, not yet formally made), the GENIUS Act's operative date, and PERG 19 guidance are all live, moving targets across this series.

Response
Check a rule's own commencement or consultation status before treating it as binding.

Knowledge Check

Five questions on the thesis, the headline figures, and the series map.

1. What is this series' central thesis?

A - Stablecoins are primarily a criminal technology that legitimate finance should avoid
B - Stablecoins are becoming regulated money infrastructure and major illicit-finance infrastructure at the same time, about the same instruments
C - Stablecoin regulation has fully solved the illicit-finance risk
D - Illicit use of stablecoins is declining as regulation increases

2. Are the 84% (Chainalysis) and ~$141bn (TRM) figures directly comparable or additive?

A - Yes, they can be added for a combined illicit-finance total
B - No, one is a share of measured illicit volume and the other is an absolute dollar-receipts figure from a different provider; they measure different things
C - No, because one of the two figures has been retracted
D - Yes, since both come from calendar year 2025

3. Does the $72bn A7A5 figure from Guide 4 add to the ~$141bn TRM total, or is it already included in it?

A - It adds to the total, giving roughly $213bn combined
B - It's already a subset within the $141bn figure; summing them would double-count
C - The two figures are from entirely unrelated providers with no relationship at all
D - The $72bn figure has since been superseded and should not be cited

4. Which published guide directly addresses whether HMT's systemic recognition guarantees FCA authorisation?

A - Guide 1, the FCA authorisation perimeter guide
B - Guide 2, which states the two decisions are legally independent
C - Guide 4
D - Guide 5

5. Where does the fuller two-tier Stablecoin Due Diligence Framework checklist live?

A - In this guide, in full
B - In Guide 1; this guide only gives the introductory checklist version
C - In Guide 3, alongside the SAR checklist
D - It doesn't exist anywhere in the series

0/5

Frequently Asked

FAQ

Is this guide a summary of the other guides? +

No. It's the entry point and navigation layer, written to stand on its own and route you to the guide that actually goes deep on your question. Reading this guide alone won't give you Guide 2's field-by-field regulatory comparison, Guide 3's lifecycle map, Guide 4's sanctions-status detail, or Guide 5's freeze-mechanism taxonomy; it tells you which one to read for each.

Why is this "Guide 0" if it's the first thing to read? +

Because it was drafted last and published first, deliberately. Writing the hub after Guides 2 to 5 existed meant every cross-reference and figure here could be checked against what those guides actually contain, rather than against an earlier plan that drafting and correction rounds might have changed. The numbering reflects draft order, not reading order.

Which guide should I read next if I only have time for one? +

Depends on your actual question, not a fixed recommendation, that's the point of the series map above. A licensing or capital question about a systemic issuer goes to Guide 2; a question about investigative visibility once a stablecoin leaves an exchange goes to Guide 3; a sanctions-evidence question goes to Guide 4; a question about what a specific freeze or seizure actually accomplished goes to Guide 5.

Are the illicit-finance figures here the same ones used in Guide 4? +

Related, not identical. The ~$141bn TRM figure here is a series-wide, all-stablecoin illicit-receipts figure for FY2025. Guide 4's own $72bn TRM figure measures the A7A5 network specifically, a narrower subset within that same $141bn total. Guide 4 sources the $72bn figure to TRM's earlier 28 January report; TRM's later 17 February article, the same one behind this guide's $141bn figure, expressly places that amount within the $141bn total. Cite each on its own terms; don't treat them as duplicates or as additive.

Does the due diligence checklist here replace a real risk assessment? +

No. It's an introductory filter, five questions worth asking before deciding which part of the series, or what other resource, you actually need. The fuller two-tier checklist is in Guide 1; this guide deliberately doesn't attempt to reproduce that depth.

Quick Reference

At a glance

Four patterns, the risk that makes each one look routine, the signal that gives it away, and the response that fits.

💾 Save as image

🔢
The Single Number

Two accurate figures from different providers aren't automatically additive.

Risk
A percentage and a dollar figure quoted as one combined finding.

Signal
Different providers, metrics, and measured universes.

Response
Name the provider, year, and metric every time.

🧭
The Wrong Guide

A question routed by title, not by what the guide actually covers.

Risk
A published guide's answer gets missed in favour of the guide whose title looks closer.

Signal
The question's subject and the title-level topic don't quite match.

Response
Check the series map's content column, not the title alone.

📋
The Retrofitted Rulebook

Generic crypto rules applied where a stablecoin-specific regime governs.

Risk
General guidance overrides a more specific joint regime.

Signal
The question concerns backing, capital, safeguarding, or redemption for a systemic issuer.

Response
Check for a displacing stablecoin-specific rule first.

📸
The Static Snapshot

A moving regulatory target treated as settled because it sounds final.

Risk
Draft or proposed rules cited as already in force.

Signal
The Code of Practice, the GENIUS Act, and PERG 19 are all live and moving.

Response
Check commencement or consultation status before treating a rule as binding.

Evidence and Methodology

Primary sources

The three headline figures were checked directly against the primary releases below. Cross-references to Guides 2 through 5 point to the specific sections of those guides where the underlying material is verified in full; this guide doesn't re-verify what those guides have already closed.

- Chainalysis, 2026 Crypto Crime Report Introduction, published 8 January 2026, updated 12 June 2026.

- TRM Labs, Stablecoins at Scale: Broad Adoption and Highly Concentrated Illicit Networks, 17 February 2026.

- DefiLlama, Total Stablecoins Market Cap, retrieved 28 December 2026 at about 19:26 UTC (stablecoins API, sum of circulating USD value across the 368 USD-pegged assets with positive supply, out of 491 listed assets of all peg types; $280.3bn nominal, $280.0bn price adjusted).

- CoinGecko, Stablecoins category market capitalisation, retrieved 28 December 2026 at about 19:24 UTC through the CoinGecko categories API ($277.1bn). An independent aggregator with its own asset scope and methodology, used only to check the order of magnitude.

- FinCrimeRadar, Systemic Stablecoins: The Joint Bank of England and FCA Regime, cross-referenced for the HMT recognition/FCA authorisation independence point and the systemic regime generally, not re-verified in this guide.

- FinCrimeRadar, Stablecoin Financial Crime: Unhosted Wallets, P2P Transfers and the Visibility Gap, cross-referenced for the lifecycle map and token-topology material, not re-verified in this guide.

- FinCrimeRadar, A7A5: How a Stablecoin Became Sanctions Evasion Infrastructure, cross-referenced for the $72bn A7A5 subset figure and the methodology discipline this guide applies to its own headline figures, not re-verified in this guide.

- FinCrimeRadar, Freezing a Stablecoin: What Actually Happens, cross-referenced for the intervention-capability material, not re-verified in this guide.

- Bank of England, Final sterling-denominated systemic stablecoins policy statement and Code of Practice (15 December 2026), read directly on 29 December 2026. Final policy; initial maximum issuance of £40 billion per systemic stablecoin, with the guardrail to be reviewed and expected to be raised and ultimately removed; backing assets to be segregated in a statutory trust, with those arrangements dependent on the Government legislating to confer the necessary powers on the Bank; Code of Practice final text published but to be formally made only once the enabling powers are in force; Bank and FCA joint approach to be finalised in 2027. This supersedes the 22 June 2026 policy statement this guide previously cited.

- Bank of England and FCA, approach to joint regulation of systemic stablecoin issuers (30 June 2026), read directly on 29 December 2026: HMT's recognition of a firm as a systemic stablecoin issuer "does not fetter the FCA's statutory obligation to consider the application for Part 4A permissions, including rejecting the application".

- Federal Deposit Insurance Corporation, final rule, 91 FR 82356 (14 December 2026), document 2026-25361, read directly on 30 December 2026: its background section states that the GENIUS Act was enacted on 18 July 2025 and will become effective on 18 January 2027, and the final rule is itself effective on 18 January 2027.

What is sourced and what is ours: the three headline figures and the two Bank of England statements above are sourced facts, each to its own provider or regulator. The series map, the due diligence questions, the four pattern cards and the advice on how to cite figures are our own practitioner analysis. The two vendor figures are analytics-provider estimates, not regulator findings, and a firm using them in a risk assessment should say so. They are dated, attributed figures for the period and method each provider states (for example the 63% for FY2024 in the 2025 report), and a provider's later report may restate them.

Note on the market-cap figure: This guide first gave $304.573bn, closed as of 30 August 2026 from DefiLlama's headline total, and a later same-day check of the DefiLlama stablecoins API gave about $311bn. The same API method (summing the circulating USD value of every listed stablecoin) gave $279.7bn on 6 December 2026 and was re-run on 28 December 2026, giving $280.3bn, so the total appears to have fallen since August and been broadly flat since early December if the datasets are comparable. DefiLlama's separate chart-data series gave $278.1bn on 6 December 2026 and $279.5bn for 28 December 2026, a different scope. CoinGecko's stablecoins category gave $277.1bn on 28 December 2026. The figure is a live aggregate that changes continuously, so the order of magnitude, not the exact figure, is what should be relied on.

Where To Go From Here

Two facts, one series.

Stablecoins are being built into regulated financial infrastructure and exploited as illicit-finance infrastructure at the same time, and a practitioner who only tracks one side will misjudge the cases that touch both. The four published guides in this series each go deep where this one only points.

← Back

Knowledge Hub

1 of 6 in the Stablecoin Series

Next →

Stablecoin Financial Crime →

Contents

The Thesis
Headline Figures
Series Map
01 · The Single Number
Due Diligence Framework
02 · The Wrong Guide
Knowledge Check
FAQ
At a Glance
Conclusion

Your Scenario Score

Scenarios attempted0 / 2

Correct answers0

Wrong answers0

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
