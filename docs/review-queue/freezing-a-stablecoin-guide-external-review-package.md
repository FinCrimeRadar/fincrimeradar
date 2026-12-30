# External review package: Freezing a Stablecoin

Page: `/freezing-a-stablecoin-guide.html` (changes_required). Prepared 30 December 2026; section 2 and 3 regenerated on branch `content/regulatory-remediation-final` after `main` `eefea9c`.

Status: **PREPARED, NOT REVIEWED. No independent page-level review outcome is recorded here.** Only the founder records a reviewer name, date and verdict, and only from a review that was actually run outside the Claude Code session (ChatGPT or Codex, per CLAUDE.md section 7). Claude Code launched no review. Existing claim-level ledger notes are not page-level reviews and are not counted.

Ledger entries for this page: 13. Statuses: {'verified': 12, 'retained-as-estimate': 1}.

Claims that require this external review (CLAUDE.md section 7): which regulation applies to which entity or activity, statutory applicability, what an authority legally established, and any definition that determines a scenario outcome, as listed in section 2 and in the page text.

## 0. Known concerns for the reviewer

Register concern: time-sensitive stablecoin terms and the Huione and USDH facts need a current recheck. The Federal Register link (document 2026-25361) was repaired to the slugged URL on 30 December 2026 and the ledger source URL synchronised. Reviewer to confirm the GENIUS Act timing statements (enacted 18 July 2025, effective 18 January 2027) and the issuer freeze and seize capability descriptions against current terms and the primary documents.

Follow-up 30 December 2026 (second scoped review): the statement that every mechanism in the taxonomy is targeted was narrowed to most, with the contract-wide pause (M6) excepted. Final remediation 30 December 2026 (ChatGPT scoped review verdict on this page: HOLD, High): Circle burn and pause descriptions limited to the documented EVM FiatToken design; Tether's Ethereum USDT contract publishes a distinct owner-only destroyBlackFunds function (read from Sourcify verified source); Huione freezing issuer no longer described as American; USDH described as an advertised capability not independently demonstrated; Huione freeze not treated as necessarily contractual discretion; Bank of England final policy and Code text of 15 December 2026, Code not yet formally made; GENIUS Act effective-date treatment preserved.

## 1. Reviewer prompt (paste-ready)

You are an independent regulatory and factual reviewer, separate from the author. Review the page text and ledger claims below. For every ledger claim, check the wording against the cited primary source and report PASS, PASS WITH REFINEMENT or FAIL, quoting the source wording where you disagree. Then check, with the page text: (1) regulatory applicability, scope, conditions and legal effect are stated precisely; (2) every scenario, quiz answer and feedback string separates what the source establishes, how the page applies it, and what it recommends; (3) no inference or recommendation is presented as the wording or mandatory conclusion of an authority; (4) enforcement actions are described as allegations, investigations or findings exactly as the source describes them; (5) statements about FinCrimeRadar's own sourcing or verification are accurate; (6) dated figures and designations are still current at the review date. Finish with an overall verdict, PASS or HOLD, and a numbered list of bounded corrections. Do not suggest changes beyond accuracy.

## 2. Ledger claims as recorded

| Ledger ID | Status | Claim text as recorded | Primary source | Verified on |
| --- | --- | --- | --- | --- |
| `freezing-a-stablecoin-guide.fincen-huione-29m-freeze.001` | verified | FinCEN's notice of proposed rulemaking (90 FR 18934, 5 May 2025) states that in July 2024 one stablecoin issuer froze convertible virtual currency valued at over USD 29 million in a Huione Group wallet because it was associated with certain activities. Read in the primary NPRM PDF via the govinfo.gov mirror; the quoted passage is in the original working text. FinCEN's text does not state on what basis the issuer acted (its own contractual discretion, a legal request or otherwise); the guide does not describe the freeze as necessarily contractual discretion, and does not describe the issuer as American or give it any nationality. The issuer is identified as Tether only through a press report cited in a FinCEN footnote. | FinCEN, Special Measure Regarding Huione Group, as a Foreign Financial Institution of Primary Money Laundering Concern (NPRM), 90 FR 18934 (Financial Crimes Enforcement Network (FinCEN), US Department of the Treasury) https://www.govinfo.gov/content/pkg/FR-2025-05-05/pdf/2025-07837.pdf | 2026-12-30 |
| `freezing-a-stablecoin-guide.fincen-usdh-unfreezable-positioning.001` | verified | Independently verified directly against the same primary FinCEN NPRM PDF: "In September 2024, Huione Group launched USDH, a stablecoin it explicitly advertised as 'unfreezable' and 'not restricted by traditional regulatory agencies.'" Footnote 87, checked directly, sources this to Huione's own marketing material: "Huione Crypto, USDH is a stable currency in one word!, https://huione.io/en-us/introduce." This is FinCEN's own primary-source restatement of Huione's own advertised claims, not FinCEN's independent editorialising; preserve that distinction in the guide. Separately, FinCEN's own text goes further than a bare restatement, its own characterisation, not a quoted Huione claim: "By offering USDH, which is 'unfreezable,' even upon a lawful request from law enforcement, Huione Group facilitates and profits from money laundering, benefiting TCOs and DPRK actors exfiltrating the proceeds of their crimes." Keep the quoted Huione marketing language ("unfreezable," "not restricted by traditional regulatory agencies") separate from FinCEN's own inferential characterisation ("even upon a lawful request from law enforcement," the money-laundering-facilitation conclusion), the guide's Source/Application/Action discipline applies directly here. | FinCEN, Special Measure Regarding Huione Group, as a Foreign Financial Institution of Primary Money Laundering Concern (NPRM), 90 FR 18934 (Financial Crimes Enforcement Network (FinCEN), US Department of the Treasury) https://www.govinfo.gov/content/pkg/FR-2025-05-05/pdf/2025-07837.pdf | 2026-08-30 |
| `freezing-a-stablecoin-guide.circle-usdc-terms-freeze-basis.001` | verified | Circle's USDC terms should not be described as giving a general discretionary contractual right to freeze. The basis for freezing is set out in Circle's named Stablecoin Access Denial Policy. The wording was corrected on 2026-08-30 after external review. | Circle, USDC Terms of Use (Circle Internet Financial) https://www.circle.com/legal/usdc-terms | 2026-12-28 |
| `freezing-a-stablecoin-guide.genius-act-freeze-seize-requirement.001` | verified | The GENIUS Act (Public Law 119-27), enacted 18 July 2025, contains a requirement on issuers connected to freezing and seizing stablecoins in response to a 'lawful order', defined in paragraph (16). The exact wording was checked against the primary law text and is recorded in the original working text. | GENIUS Act (Guiding and Establishing National Innovation for U.S. Stablecoins Act), Public Law 119-27, 18 July 2025 (United States Congress) https://www.congress.gov/119/plaws/publ27/PLAW-119publ27.pdf ; also: OCC final rule, 91 FR 67000 https://www.federalregister.gov/documents/2026/10/23/2026-21706/implementing-the-guiding-and-establishing-national-innovation-for-us-stablecoins-act-for-the | 2026-12-28 |
| `freezing-a-stablecoin-guide.circle-pauser-role-circuit-breaker.001` | verified | Circle's documentation of its EVM FiatToken contract design (stablecoin-evm) describes a Pauser role, distinct from the Blacklister role, that can pause the contract, preventing all transfers, minting and burning network-wide. The description is limited to that documented EVM design. | Circle (stablecoin-evm repository), Token Design documentation (Circle) https://github.com/circlefin/stablecoin-evm/blob/master/doc/tokendesign.md | 2026-08-30 |
| `freezing-a-stablecoin-guide.secondary-sourced-cases-not-independently-verified.001` | retained-as-estimate | Three illustrative freeze cases in the guide rest on secondary reporting and were not independently verified. A fourth, previously on this list, was checked against Circle's Access Denial Policy and is now cited as a primary source. | Multiple secondary sources on Circle freeze practice and disputed cases, not independently confirmed against primary court records this session (Multiple (The Block, CCN)) not applicable, secondary-sourced only | 2026-08-30 |
| `freezing-a-stablecoin-guide.tether-usdt-terms-freeze-basis.001` | verified | Tether's own USDT terms (the usdt tab of its legal page, not the homepage) set out Tether's basis for freezing. A mislabelling in the earlier wording was corrected on 2026-08-30 after external review; the terms text relied on is recorded in the original working text. | Tether, USDT Terms of Service (Tether International) https://tether.to/en/legal/?tab=usdt | 2026-12-28 |
| `freezing-a-stablecoin-guide.circle-access-denial-policy.001` | verified | Circle's Stablecoin Access Denial Policy is a real, standalone document and is the document that Circle's live USDC terms refer to. It was fetched and checked directly, not accepted on a secondary description. | Circle, Stablecoin Access Denial Policy (Circle Internet Financial LLC) https://6778953.fs1.hubspotusercontent-na1.net/hubfs/6778953/Blog%20Posts/Circle%20Stablecoin%20Access%20Denial%20Policy_pdf.pdf | 2026-12-28 |
| `freezing-a-stablecoin-guide.circle-burn-mechanism-correction.001` | verified | The guide's description of the token-burning mechanism was corrected on 2026-08-30 after external review, checked against Circle's own tokendesign.md. The corrected mechanism is recorded in the original working text. SCOPE (30 December 2026): this description is limited to Circle's documented EVM FiatToken design (the stablecoin-evm repository). It is not a statement about every issuer's contract architecture. Tether's published Ethereum USDT contract has a distinct owner-only destroyBlackFunds function (see claimId freezing-a-stablecoin-guide.tether-usdt-destroyblackfunds.001), so the guide no longer says that no issuer architecture supports destruction of funds at a blocked address. | Circle (stablecoin-evm repository), Token Design documentation (Circle) https://raw.githubusercontent.com/circlefin/stablecoin-evm/master/doc/tokendesign.md | 2026-12-30 |
| `freezing-a-stablecoin-guide.occ-genius-final-rule-23oct2026.001` | verified | On 23 October 2026 the OCC published a final rule implementing the GENIUS Act for issuers within its jurisdiction (91 FR 67000, effective 18 January 2027). The rule text states that the GENIUS Act will be effective on 18 January 2027, restates the statutory requirement that a permitted payment stablecoin issuer have the technological capability to comply, and will comply, with the terms of any lawful order, and says the final rule does not use the terms 'freeze' and 'seize', which the OCC may consider defining in a forthcoming rule on BSA/AML and sanctions. | Implementing the GENIUS Act for the Issuance of Stablecoins by Entities Subject to the Jurisdiction of the OCC, 91 FR 67000 (Federal Register / OCC) https://www.federalregister.gov/documents/2026/10/23/2026-21706/implementing-the-guiding-and-establishing-national-innovation-for-us-stablecoins-act-for-the ; also: GENIUS Act Regulations: Final Rule (OCC Bulletin 2026-50) https://www.occ.gov/news-issuances/bulletins/2026/bulletin-2026-50.html | 2026-12-29 |
| `freezing-a-stablecoin-guide.fdic-genius-final-rule-14dec2026.001` | verified | On 14 December 2026 the FDIC published a final rule (91 FR 82356, document 2026-25361, effective 18 January 2027) covering approval requirements for payment stablecoin issuance by subsidiaries of FDIC-supervised insured depository institutions and GENIUS Act requirements and standards for FDIC-supervised permitted payment stablecoin issuers and insured depository institutions. Its background section states that the GENIUS Act was enacted on 18 July 2025 and will become effective on 18 January 2027. | FDIC, Approval Requirements for Issuance of Payment Stablecoins by Subsidiaries of FDIC-Supervised Insured Depository Institutions and GENIUS Act Requirements and Standards for FDIC-Supervised Permitted Payment Stablecoin Issuers and Insured Depository Institutions (Final Rule), 91 FR 82356 (Federal Register) https://www.federalregister.gov/documents/2026/12/14/2026-25361/approval-requirements-for-issuance-of-payment-stablecoins-by-subsidiaries-of-fdic-supervised-insured | 2026-12-29 |
| `freezing-a-stablecoin-guide.tether-usdt-destroyblackfunds.001` | verified | The verified source of Tether's USDT token contract on Ethereum (address 0xdAC17F958D2ee523a2206206994597C13D831ec7, TetherToken.sol) contains functions addBlackList and removeBlackList (owner-only) and a distinct owner-only function destroyBlackFunds(address) which requires the address to be blacklisted, sets that address's balance to zero and reduces total supply by the same amount. The guide uses this only to show that an issuer's contract architecture can include a destruction function for a blacklisted address, in contrast to Circle's documented EVM FiatToken design. It does not say that Tether has used the function in any particular case, and it does not describe other chains or other issuers' contracts. | TetherToken.sol, verified contract source for Tether USDT on Ethereum (Sourcify) (Sourcify (verified contract repository); contract deployed by Tether) https://sourcify.dev/server/v2/contract/1/0xdAC17F958D2ee523a2206206994597C13D831ec7?fields=sources | 2026-12-30 |
| `freezing-a-stablecoin-guide.boe-final-ps-code-not-yet-made.001` | verified | The Bank of England published its final policy statement for sterling-denominated systemic stablecoin issuers on 15 December 2026, together with the final text of its Code of Practice. The Bank says it will formally make the Code of Practice only once the enabling powers are in force, so the Code is not yet in force. The guide previously described the Code as draft, consultation-stage material, which was superseded by this publication. | Final sterling-denominated systemic stablecoins policy statement and Code of Practice (Bank of England) https://www.bankofengland.co.uk/paper/2026/ps/final-sterling-denominated-systemic-stablecoins-ps-and-code-of-practice | 2026-12-30 |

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
Freezing a Stablecoin: What Actually Happens

🧊 Stablecoin Series · Intervention Mechanisms

Freezing a Stablecoin:
What Actually Happens

"Freeze" is the word everyone reaches for, and it hides three different kinds of thing: the technical mechanisms that actually act on a token or account, the authority bases that trigger a mechanism being used, and the structural factors that can stop any of it from reaching the asset regardless. Flattening the three into one word is where investigations, screening reports, and vendor pitches go wrong.

Written by Pratik Zanke

⏱ 37 min read
🔎 Interactive
🎓 Practitioner Level
📋 2 Scenarios

Part of FinCrimeRadar's Stablecoin Series, which also covers why stablecoins became a compliance priority, the FCA's authorisation and safeguarding regime for UK issuers (Guide 1), the joint Bank of England/FCA regime for systemic stablecoins, unhosted wallets and the P2P visibility gap, and how a single stablecoin became sanctions-evasion infrastructure. This guide assumes none of that reading; where another guide is referenced for a specific point, it's named and linked directly. All six guides in the series are now published.

Guide 0
Guide 3
Guide 2
Guide 4
Guide 5
Guide 1

Primer

Mechanisms, authority, and structure, not one word

A journalist writes that an exchange "froze" a user's stablecoins. A regulator's press release says an issuer "froze" a wallet linked to a fraud network. A different report says a court "seized" the same class of asset. A vendor pitches a token as "unfreezable." All four sentences use freeze-adjacent language, and collapsing them into one word hides a real distinction: some of them describe a technical mechanism (an actual action taken on a token or account), some describe an authority basis (the legal or contractual trigger that causes a mechanism to be invoked), and one describes a structural factor (a limit on whether any mechanism reaches the asset at all, regardless of who's trying). This guide exists because flattening those three categories into "freezing" causes real practitioner mistakes: treating a legal compulsion as if it were itself a mechanically distinct action separate from the mechanisms that carry it out, assuming a burn function can destroy funds sitting at any blacklisted address rather than only tokens a minter already holds, assuming an exchange-level account freeze means the token itself is blocked on-chain, or assuming "unfreezable" marketing language describes an actual legal or technical impossibility rather than a design choice an issuer can reverse.

The approach here separates six technical mechanisms, three authority bases that trigger them, and one structural factor that can defeat any of them, kept in those three tiers throughout rather than forced into one flat list. The central worked example is a real, documented contrast: in July 2024 a stablecoin issuer froze more than $29 million connected to a Cambodia-based marketplace group called Huione (FinCEN's text does not name the issuer, and its footnote cites press reporting that names Tether), and two months later that same group launched its own stablecoin, USDH, which FinCEN records as advertised as 'unfreezable'. Both halves of that contrast are verified directly against a US Treasury regulatory filing, not a secondary summary of it, and the guide uses it throughout to make the taxonomy concrete rather than abstract.

How to use this guide
Work through the three tables below, mechanisms, authority bases, and the structural factor, before describing any real-world event as a "freeze." Then check the Huione/USDH case study and the issuer-terms comparison before assuming any two stablecoin issuers have the same freeze authority, they don't necessarily, and this guide checked Circle's and Tether's own terms and Circle's own Access Denial Policy directly rather than assuming parity or taking a general Terms clause as the whole picture.

The Taxonomy

Six mechanisms, three authority bases, one structural factor

It's worth stating the shape of this section before the tables, because a flat list of ten items would itself mislead: some of the ten are technical actions, some are legal or contractual triggers that cause an action to be taken, and one is a structural limit on whether any action reaches the asset at all. Treating a trigger as though it were a mechanically distinct action, or vice versa, is exactly the kind of imprecision this guide is built to avoid, so the three categories are kept separate throughout rather than forced into one list.

Mechanisms: the technical or operational actions

Each of these is something that actually happens to a token, account, or asset. Any of them can be invoked by more than one authority basis below, that's the point of separating the two tables.

#MechanismWho actsBasisNot to be confused with

M1Address denylistingThe issuer, via a smart-contract role built into the tokenOn Circle's documented EVM design (the stablecoin-evm FiatToken contracts), the "Blacklister" role is address-specific by design, per Circle's own token design documentation: it "prevent[s] all transfers to or from a particular address, and prevents that address from minting or burning"Stops that address from acting; on Circle's documented EVM design it does not, by itself, destroy the tokens sitting there (M2). Other issuers' contracts differ

M2Token burningOn Circle's documented EVM design, a minter, on tokens the minter itself already holds. On Tether's published Ethereum USDT contract, the contract owner, on the balance of a blacklisted addressPer Circle's own documentation of its EVM FiatToken, burn is a minter-only function: "the minter must have a balance greater than or equal to the amount... A minter can only burn tokens which it owns," typically the terminal step of a redemption flow, not an enforcement action against a third party's address. By contrast, the verified source of Tether's Ethereum USDT contract (source 13) publishes a distinct owner-only function, destroyBlackFunds, which requires the address to be blacklisted, sets its balance to zero and reduces total supplyThe mechanism depends on the issuer's contract architecture. On Circle's documented EVM design, denylisting an address (M1) stops that address from burning its own tokens and does not give Circle a separate function to destroy tokens there. On Tether's Ethereum USDT contract, such a function exists in the published code. This guide has not examined other issuers' or other chains' contracts, and whether and when any issuer has used such a function is not established here

M3Redemption refusalThe issuer, at its own fiat off-ramp specificallyA commercial-channel decision, not an on-chain transactionAffects converting the token to fiat, not whether the token can move on-chain (M1)

M4Custodian freezeA third-party custodian holding the asset for a clientThe custodian's own client agreement, independent of the issuer entirelyThe issuer may take no action at all while this happens

M5Exchange account freezeA centralised exchange, at the account levelThe exchange's own user agreement, independent of the issuer entirelyDoesn't touch the token contract; the on-chain asset itself may remain fully mobile (M1 not triggered)

M6Smart contract restriction (pause)The issuer, via a contract-wide circuit-breaker roleOn Circle's documented EVM design, the FiatToken "Pauser" role halts all transfers, minting, and burning for every holder at once, per Circle's own documentationNot address-specific, unlike M1; a single pause event affects the entire token, not one wallet

Authority bases: what triggers a mechanism, and under what logic

None of these is itself an on-chain or account-level action. Each is a reason a mechanism above gets invoked, and the same mechanism, most often address denylisting, can be triggered by any of the three.

#Authority basisWho decidesBasisNot to be confused with

A1Issuer discretionThe issuer, exercising its own contractual judgmentA decision point, not a mechanism in itself; it results in one or more mechanisms above being invoked. See the issuer-terms comparison below for how differently Circle's and Tether's own terms actually define this discretionThe decision to act (A1) versus the specific mechanism that carries it out (M1-M6)

A2Lawful-order compulsionA court or authorised government agency, compelling the issuer or custodian to actA "lawful order," a term the GENIUS Act now defines in US federal statute as covering an order to "seize, freeze, burn, or prevent the transfer" of stablecoins, four different possible outcomes under one legal trigger, meeting stated particularity and review conditionsNot itself a mechanically distinct tenth action parallel to M1-M6; it's satisfied by executing one of those mechanisms. Don't describe it as "seizure" alone, that's one of four outcomes it can compel, not a synonym for the whole category

A3Sanctions designationThe issuer, exchange, or custodian, compelled by sanctions lawA compliance obligation triggered by a designation (e.g. an OFAC listing), not a discretionary judgment callExecuted through M1, M3, M4, or M5, not a parallel mechanism of its own; the legal trigger is compulsory where A1 is discretionary

Structural factor: a limit, not an action or an authority

#FactorNatureBasisNot to be confused with

S1Cross-chain complicationNo one decides this; it's a structural limitation on reachCross-referenced from FinCrimeRadar's own token-topology work6, already verified there against FATF's cross-chain interoperability finding and Circle's own bridged-token documentationAny mechanism above (M1-M6), triggered by any authority basis above (A1-A3), may simply not reach a bridged or wrapped copy of the same token on another chain

A few distinctions in these tables cause most of the real-world confusion, worth stating in prose. Issuer discretion (A1) is a decision, not an action; address denylisting (M1) is the specific technical instruction that most often carries a freeze decision out, though in principle a decision could be executed a different way. Denylisting (M1) and a contract-wide pause (M6) are both smart-contract-level actions built into the same token, but one targets a single address and the other stops the token for every holder simultaneously, confusing the two badly overstates or understates the scope of what actually happened. An exchange account freeze (M5) and a custodian freeze (M4) are both third-party actions independent of anything the issuer does; a user can be locked out of an exchange account while the underlying token remains fully transferable on-chain, and vice versa. And reversibility needs its own caveat: address denylisting (M1) is technically reversible by the same issuer that imposed it, but technically reversible is not the same as legally reversible, where a lawful order (A2) compelled the freeze in the first place, the issuer cannot simply reverse it on its own initiative while that order remains in force; reversal in that case depends on the compelling authority, not the issuer's own discretion.

Case Study

Huione and USDH: a freeze, then a pitch to make freezing impossible

A documented example of an issuer freezing funds linked to Huione sits inside a US Treasury Financial Crimes Enforcement Network (FinCEN) rulemaking, not a press release or a blog post. FinCEN's own text states: "in July 2024, when one stablecoin issuer froze CVC valued at over USD 29 million that was located in a Huione Group CVC wallet because it was 'associated with activities allegedly linked to fraudulent and transnational criminal operations.'" FinCEN's own notice refers to "one stablecoin issuer" without naming it in the body text; the notice's own footnote cites contemporaneous reporting, The Record, 15 July 2024, "Tether freezes $29 million of cryptocurrency connected to Cambodian marketplace accused of fueling scams", identifying the issuer as Tether. FinCEN's text does not say on what basis the issuer acted, whether on its own contractual discretion (A1), in response to a legal request (A2) or otherwise, so this guide does not treat the Huione freeze as necessarily an exercise of contractual discretion. That's an important distinction to state precisely: this is FinCEN's own citation chain naming Tether via a named press source, not this guide importing an untethered secondary claim on its own initiative. FinCEN's own body text still doesn't name Tether directly, so treat the identification as resting on FinCEN's own footnoted source, not on FinCEN's own prose. This isn't a one-off in a superseded draft either: FinCEN's own final rule on Huione, issued 15 October 2025, was checked directly against its own text and repeats the identical pattern at its own footnote 98, the same anonymised "one stablecoin issuer" body text, the same citation to the same 15 July 2024 Record article naming Tether. The identification and the $29 million figure carry through unchanged from the proposed rule to the final rule.

Two months later, per the same FinCEN filing, Huione Group launched its own answer to that freeze: "In September 2024, Huione Group launched USDH, a stablecoin it explicitly advertised as 'unfreezable' and 'not restricted by traditional regulatory agencies.'" That "unfreezable" language is FinCEN's own primary-source restatement of Huione's own marketing claim, not FinCEN's editorialising, keep the two separate. FinCEN's own characterisation goes further, in its own voice rather than quoting Huione: it states that Huione Group, "by offering USDH, which is 'unfreezable,' even upon a lawful request from law enforcement," facilitates money laundering benefiting transnational criminal organisations and DPRK actors. That sentence is FinCEN's own regulatory conclusion, an application of its authority to the facts, distinct from both the underlying Huione marketing claim and from the earlier freeze event itself.

Read against the tables above, USDH is best understood as a stablecoin that Huione advertised as unfreezable, which on its face suggests an intention to decline issuer-level freezing (A1) and an address-denylisting mechanism (M1). That is an advertised capability, not an independently demonstrated one. This guide has not examined USDH's contract, issuer arrangements or on-chain behaviour, so whether the token can or cannot in fact be frozen is not established here, and the claim shouldn't be taken at face value merely because it is widely reported; what is verified is that FinCEN's own text treats the marketing claim as real enough to build a regulatory finding on, in both the proposed and now the confirmed final rule.

Where the GENIUS Act fits, and where it doesn't yet
US federal law now defines a "lawful order" to include an order to "seize, freeze, burn, or prevent the transfer" of a stablecoin, four different possible outcomes under a single legal trigger, not a single action synonymous with "seizure." It separately requires that "a permitted payment stablecoin issuer may issue payment stablecoins only if the issuer has the technological capability to comply, and will comply, with the terms of any lawful order," per the GENIUS Act, enacted 18 July 2025. That is a real, verified, statutory authority basis (A2, lawful-order compulsion), executed through whichever of mechanisms M1-M6 fits the order, not a parallel mechanically distinct mechanism of its own, and distinct from any issuer's own contractual freeze clause (A1). It is not, however, the operative legal standard as at 28 December 2026: the Act's own effective-date clause sets its operative date at the earlier of 18 months after enactment, roughly 18 January 2027, or 120 days after final implementing regulations are issued. The OCC has since published a final rule implementing the Act for issuers within its jurisdiction (23 October 2026, 91 FR 67000), which states that the Act will be effective on 18 January 2027 and is itself effective on that date; the OCC rule does not define "freeze" or "seize" and says it may consider doing so in a forthcoming BSA/AML and sanctions rule. The FDIC has also published a final rule (14 December 2026, 91 FR 82356, effective 18 January 2027) that likewise describes the Act as becoming effective on 18 January 2027. Treasury's proposed rule of 18 August 2026 and the Federal Reserve's proposal of 29 September 2026 had not been finalised in the Federal Register search run on 28 December 2026. This guide makes no statement about the status of any other agency's rules or proposals, and that search is a snapshot on one date. Treat "USDH would violate the GENIUS Act" as premature until the Act's effective date passes and a specific issuer's position is actually analysed, and treat "the GENIUS Act imposes no freeze-capability requirement" as equally wrong, both statements collapse an enacted-but-not-yet-operative statute into something simpler than it is.

Comparing issuer terms directly, not assuming parity

Circle's own live USDC Terms of Use carry two clauses worth separating, not blending. A general "Blocked Addresses & Forfeited Funds" clause states Circle "reserves the right to 'block' certain USDC addresses and, if such addresses are Circle custodied addresses, freeze associated USDC (temporarily or permanently) that it determines, in its sole discretion, may be associated with illegal activity or activity that otherwise violates these Terms." Read on its own, that clause sounds like open-ended discretion. A separate, specifically named "Blocklisting" clause immediately follows it: "USDC is issued and redeemed in accordance with Circle's blocklisting policy. Circle reserves the right to block the transfer of USDC to and from an address on chain as permitted under the blocklisting policy," and that clause hyperlinks, in Circle's own live Terms, directly to Circle's Stablecoin Access Denial Policy, a separate document this guide fetched and checked directly rather than assuming its contents from the general clause alone. That Policy's own text is much narrower than the general clause reads on its own: "Circle will not deny access to individual addresses, other than in circumstances that strictly conform to the requirements set forth under Part 3, Policy Exceptions," and Part 3 lists exactly three: a determination, in Circle's sole discretion, that a threat to the security, integrity, or reliability of the Circle Stablecoin network exists; a law, regulation, or legal order from a recognised US or French authority or court, or other governmental authority with jurisdiction over Circle; or certain urgent law-enforcement requests pending a court order, government requests based on sanctions-related activity or imminent national security threats, or court orders pending completion of the Mutual Legal Assistance Treaty process or another applicable diplomatic process. Reversal isn't unconditional either: the Policy states Circle may lift an access denial "upon formal confirmation" from the relevant authority that the underlying obligation no longer applies, or that a security incident is resolved, not simply whenever Circle itself chooses to. This guide cannot fully resolve from the Terms' text alone whether the broader "Blocked Addresses" clause is itself constrained by the same three-exception Policy or operates as a separate, wider basis; state both clauses precisely rather than assuming either answer. Separately, on a distinct legal basis from either clause above, Circle's Terms state "Circle may also be required to freeze USDC and/or surrender associated USD held in Segregated Accounts in the event it receives a legal order from a valid government authority requiring it to do so." One more scope point worth stating plainly: Circle's own Terms open with the note that "these USDC Terms... only apply to holders of USDC located outside of the European Economic Area," EEA holders are directed to a separate USDC White Paper; this guide has not checked that separate document.

Tether's own live USDT Terms of Service, checked directly rather than assumed to mirror Circle's, use noticeably broader language, and "Prohibited Use" is worth naming precisely rather than shorthanding as a sanctions clause: it's a single defined term covering a long, heterogeneous list, money laundering and sanctions evasion sit alongside tax evasion, using illegally obtained funds, providing false registration information, operating multiple accounts or "throwaway" wallets, circumventing jurisdiction restrictions with a VPN, and more, all bundled under one "Prohibited Uses" definition. That clause states that where Tether "determines or suspects" a Prohibited Use, it "may address such Prohibited Use through an appropriate sanction, in its sole and absolute discretion," and that such a sanction "may include... freezing or confiscation of any Fiat, funds, property, proceeds, Tether Tokens or any Digital Tokens in any Tether Tokens Wallet or other User Wallet; blacklisting any Digital Tokens Address which holds Tether Tokens." A separate general clause states Tether "may suspend or terminate your access to the Site or any of the Services, freeze any Tether Tokens held by you, or terminate your Tether Token Wallet, as required by applicable Law or where Tether, in its sole discretion, determines it is prudent to do so." A further clause states Tether "may, at its sole and absolute discretion, seize and deliver your property to any applicable Government, law enforcement, or other authorities." One scope point applies here too: Tether's own Terms state they "apply to users of tether.to and app.tether.to," and that a user agrees to them "by purchasing or redeeming a Tether Token through the Site or transferring Tether Tokens into or from a Tether Tokens Wallet." That's a contractual scope tied to direct users of Tether's own platform and Services, not, by itself, proof of contractual authority over every secondary-market holder who has never touched tether.to directly; the on-chain blacklisting mechanism itself, being enforced by the token contract's own code rather than by contract law, is a separate question from who has agreed to these Terms, and operates on whichever address the blacklister role targets regardless of contractual privity.

The practitioner point isn't that one issuer is stricter than the other in practice, this guide hasn't independently verified freezing frequency or operational behaviour for either issuer, only their published terms and policies. The point is textual and structural: Tether's broad discretionary language sits in one place, a wide "Prohibited Uses" definition plus a standalone "prudent" clause, both scoped contractually to defined users of its own platform. Circle's discretionary language is split across a broad general clause and a specifically named, materially narrower policy document that its own Terms link to directly, with an EEA carve-out on top. Don't read either as simply "broader" or "narrower" than the other in the abstract, the comparison depends on which specific clause is actually in play. Don't assume any third issuer's terms fall somewhere on this spectrum without checking them directly.

Secondary-sourced material, not independently verified this session

Reporting exists on a New York bankruptcy court ordering Circle to maintain a blacklist tied to the Multichain Foundation liquidation (The Block, 31 October 2025); on a disputed roughly $12.6 million USDC freeze connected to a DeFi protocol called Zama (CCN, June 2026); and on public statements by Circle's CEO contrasting Circle's and Tether's freezing patterns (reported April 2026). None of these three have been checked against their own primary documents or court filings in this guide, they're noted here as illustrative of live practice, not cited with the same confidence as the FinCEN filing, either issuer's own terms, or Circle's own Access Denial Policy above.

🔒

Scenario 01 · Reading an account-level freeze

The Wrong Layer

The Wrong Layer

⚖️
What do you do?Make the call

A customer's exchange account is locked after a fraud complaint, and the exchange's notice says their "USDT has been frozen." You're drafting a case note and need to state precisely what happened.

AWrite that Tether froze the customer's tokens on-chain, since that's what "frozen" means for a stablecoin.
BWrite that the exchange froze the customer's account access, a separate action from any on-chain issuer freeze, and check the token's own denylist status independently before describing the token itself as frozen.
CAssume both happened simultaneously, since exchanges and issuers normally act together.
DTreat the exchange's own wording as authoritative and copy it into the case note unchanged.

Before You Continue

This isn't the failure and resolution question

Most mechanisms and authority bases in the taxonomy above are targeted interventions against a specific asset, address, or account, because of suspected illicit conduct or a legal compulsion tied to it. The exception is a contract-wide pause (M6), which halts transfers for every holder at once and need not be tied to any suspect, so it should not be read as a targeted measure. All of this is a different question from what happens when a stablecoin issuer itself can't continue, insolvency, a capital breach, an operational collapse. FinCrimeRadar's own guide on systemic stablecoins covers that failure-and-resolution question directly, including the Bank of England's Code of Practice and its no-suspension expectation for redemption, and this guide doesn't duplicate that material. Read "What happens when the issuer itself fails"7 for that separate track; it remains a live regulatory development area. The Bank of England published its final policy statement and the final text of the Code of Practice on 15 December 2026 14, but says it will formally make the Code only once the enabling powers are in force, so the Code is not yet in force.

One connection is worth flagging rather than developing further here: redemption refusal (M3 in the taxonomy above) is a targeted, case-specific action by a functioning issuer. A wind-down plan's own "complete redemption for all holders" strategy, discussed in the failure-and-resolution guide, is a different thing again, an issuer-wide, ordinarily permanent process triggered by the issuer's own collapse, not a targeted refusal aimed at one suspect wallet. Don't read one as a variant of the other.

📜

Scenario 02 · Reading a statute's timing

The Unfinished Mandate

The Unfinished Mandate

⚖️
What do you do?Make the call

A colleague tells you an "unfreezable" stablecoin like USDH is now flatly illegal in the US, "because the GENIUS Act requires every issuer to have freeze capability, and that law already exists."

AAgree, the Act was enacted in July 2025, so any issuer without freeze capability is already in violation.
BDisagree entirely, the requirement doesn't exist in the statute at all, only industry rumour.
CExplain that the technological-capability-to-comply requirement is real and enacted, but not yet the operative legal standard, its own effective-date clause ties that to the earlier of roughly 18 months post-enactment or 120 days after final implementing regulations, with the OCC stating that the Act will be effective on 18 January 2027, and flag it as a deadline to monitor, not a settled violation today.
DSay it doesn't matter either way, since the Act's reach over a particular issuer has not been analysed.

Cross-Chain Limits

The structural factor in practice: does the freeze even reach the token you're looking at

FinCrimeRadar's own guide on unhosted wallets and the visibility gap already works through this in depth, and this guide cross-references it rather than repeating it: before assuming any mechanism or authority basis above (M1-M6, A1-A3) actually applies to a given wallet, establish whether you're looking at the issuer's native token or a bridged or wrapped representation of it, which contract and chain actually hold the funds, who controls the bridge, and whether the issuer's own freeze or blacklist mechanism reaches that specific representation at all. That guide's own worked example, drawn from Circle's own bridged-token documentation, makes a sharper point than "the mechanism might not exist yet" on a bridged token: a standards-compliant bridged copy is typically code-identical to the native token from the moment it's deployed, meaning the freeze and blacklist mechanism, including the Blacklister and Pauser roles described in the taxonomy above, is already built in. What changes is who controls it, often a bridge operator, not the issuer, until an optional control-transfer step occurs. Read the full six-question topology checklist and the underlying FATF and Circle sourcing at "Questions to ask before assuming a freeze will work."

Four Patterns

Four patterns, four cards

🔒
The Wrong Layer

An exchange freezing an account and an issuer freezing a token are independent events with independent legal bases.

Risk
"The exchange froze it" gets treated as proof the token itself is blocked on-chain.

Signal
Exchange account freezes (M5) and issuer-level denylisting (M1) are entirely separate mechanisms.

Response
Check the token contract's own denylist status independently of any exchange notice.

📜
The Unfinished Mandate

A statute can be enacted and still not be the operative legal standard today.

Risk
"The law exists" gets treated as "the law is already in force."

Signal
The GENIUS Act's freeze-capability requirement is enacted; its own effective-date clause defers when it binds.

Response
Check a statute's own commencement or effective-date clause before treating a requirement as currently binding.

⏸️
The Contract-Wide Pause

A single address being blocked and the entire token halting are not the same scale of event.

Risk
Denylisting and a full contract pause get described interchangeably as "the token was frozen."

Signal
Circle's own Blacklister role (M1) targets one address; its Pauser role (M6) halts every holder at once.

Response
Establish which mechanism actually happened before describing the event's scope.

🌉
The Cross-Chain Blind Spot

A freeze on the native chain doesn't automatically reach every bridged copy of the same token.

Risk
A reported freeze gets treated as blocking the asset everywhere it circulates.

Signal
Bridged tokens can carry the same freeze mechanism under different control, or none reachable at all.

Response
Run the token-topology questions before reporting a freeze as complete.

Knowledge Check

Seven questions on the taxonomy, the Huione/USDH case study, and the GENIUS Act's timing.

1. Per FinCEN's own footnote, which issuer is identified, via a secondary press report, as having carried out the July 2024 Huione freeze?

A - Circle
B - Tether, named in FinCEN's own footnote via a July 2024 report from The Record, though FinCEN's body text itself only says "one stablecoin issuer"
C - Huione Group itself
D - FinCEN does not name any issuer, even in a footnote

2. Under this guide's taxonomy, what is USDH's "unfreezable" positioning best understood as?

A - A claim that lawful-order compulsion (A2) cannot legally occur
B - An advertised capability (per FinCEN's restatement of Huione's marketing) that this guide has not independently demonstrated
C - Proof that no stablecoin can ever be frozen
D - A claim FinCEN independently verified as technically accurate

3. Under the GENIUS Act's own definition, is a "lawful order" the same thing as an order to seize a stablecoin?

A - Yes, "lawful order" and "seizure" are used interchangeably in the statute
B - No, a "lawful order" can compel any of four different outcomes, seize, freeze, burn, or prevent the transfer, executed through other mechanisms, not one mechanically distinct action
C - No, "lawful order" only covers freezing, never seizure
D - The GENIUS Act does not define "lawful order"

4. Under Circle's documented EVM FiatToken design, can Circle destroy (burn) tokens sitting at an address it has blacklisted?

A - Yes, blacklisting an address automatically triggers destruction of its tokens
B - No. In that documented design burn is a minter-only function on tokens the minter itself already holds, and blacklisting only stops that address from acting. This is specific to that design: Tether's Ethereum USDT contract publishes a separate destruction function
C - Yes, but only for amounts under a fixed cap
D - No token architecture anywhere has a burn function of any kind

5. Is the GENIUS Act's technological-capability-to-comply requirement currently the binding legal standard for US issuers?

A - Yes, it took effect immediately on enactment in July 2025
B - No, the requirement doesn't exist in the statute
C - No, not yet, the Act's own effective-date clause defers it to the earlier of roughly 18 months post-enactment or 120 days after final implementing regulations, and the OCC's final rule says the Act will be effective on 18 January 2027, a date that has not yet arrived
D - It only applies to foreign issuers

6. What's the difference between Circle's Blacklister role and its Pauser role?

A - There is no difference, both are the same mechanism
B - Blacklister targets one address; Pauser halts transfers, minting, and burning for every holder of the contract at once
C - Pauser only exists on bridged tokens, never on native USDC
D - Blacklister is a legal role and Pauser is a technical one

7. If a token has been frozen on its native chain, can you assume every bridged or wrapped version of it is also blocked?

A - Yes, freezes always propagate automatically across chains
B - No, whether the mechanism reaches a bridged representation depends on that representation's own control structure, check the token-topology questions per representation
C - No, bridged tokens can never be frozen under any circumstances
D - This only matters for USDT, not USDC

0/7

Frequently Asked

FAQ

Is Tether's freeze authority the same as Circle's? +

Not textually, and the comparison is more structural than "one is broader." Tether's discretionary basis sits in one place, a wide "Prohibited Uses" definition covering far more than sanctions, plus a standalone "sole discretion... prudent" clause, both scoped contractually to users of tether.to and app.tether.to specifically. Circle's discretionary basis is split across a broad general clause and a separately named, materially narrower Access Denial Policy (three enumerated exceptions: network security threat, a law, regulation or legal order from a recognised US or French authority or court, or from another governmental authority with jurisdiction over Circle, or certain urgent law-enforcement/sanctions/national-security requests) that Circle's own Terms link to directly, plus an EEA carve-out. This guide checked both issuers' current terms and Circle's own linked policy directly rather than assuming one mirrors the other, and the same caution applies to any third issuer.

Does the GENIUS Act make "unfreezable" stablecoins illegal in the US right now? +

Not yet, and not in that flat form. The Act does create a real statutory technological-capability-to-comply requirement, but its own effective-date clause defers when that requirement actually binds, to the earlier of roughly 18 months after the Act's July 2025 enactment or 120 days after final implementing regulations. The OCC published a final rule on 23 October 2026 (effective 18 January 2027), and says the Act will be effective on that date; as at 28 December 2026 that date has not yet arrived.

If an exchange freezes my account, has the stablecoin itself been frozen? +

Not necessarily, and don't assume it either way. An exchange account freeze (M5 in this guide's taxonomy) is a third-party action independent of the issuer. Whether the token itself has also been denylisted by the issuer (M1) is a separate fact that needs checking against the token contract directly.

Can a frozen stablecoin be un-frozen, and is that the same as burning it? +

No, and the two work quite differently. Address denylisting (M1) can typically be reversed by the same issuer that imposed it, though "typically reversible" isn't the same as "always reversible on the issuer's own say-so": where a lawful order (A2) compelled the freeze, reversal depends on that authority confirming the order no longer applies, not on the issuer's own discretion. Burning (M2) is a separate mechanism, and how it works depends on the issuer's contract. On Circle's documented EVM design, burn is a minter-only function that destroys tokens the minter itself already holds, typically as the terminal step of a redemption, and blacklisting only stops that address from acting. Tether's published Ethereum USDT contract is different: it has a distinct owner-only function that destroys the balance of a blacklisted address. Whether either function has been used in a particular case is a separate question this guide does not establish.

Does a stablecoin issuer's freeze reach a bridged version of the same token on another chain? +

Not automatically, and it's a per-representation question, not a per-issuer one. FinCrimeRadar's guide on token topology works through this directly: a standards-compliant bridged copy often carries the same freeze and blacklist mechanism from deployment, but control over it may sit with a bridge operator rather than the issuer, or may not have transferred at all. Run the topology questions there before assuming either way.

Quick Reference

At a glance

Four patterns, the risk that makes each one look routine, the signal that gives it away, and the response that fits.

💾 Save as image

🔒
The Wrong Layer

An exchange freezing an account isn't the same as an issuer freezing a token.

Risk
Account freeze treated as proof of on-chain freeze.

Signal
Exchange freeze (M5) and issuer denylisting (M1) are entirely separate.

Response
Check the token contract's own denylist status independently.

📜
The Unfinished Mandate

Enacted isn't the same as operative.

Risk
"The law exists" read as "the law already binds."

Signal
GENIUS Act's own effective-date clause defers its requirement.

Response
Check a statute's own commencement clause before citing it as binding.

⏸️
The Contract-Wide Pause

One address blocked and every holder halted are different scales of event.

Risk
Denylisting and a full pause described interchangeably.

Signal
Blacklister targets one address; Pauser halts everyone.

Response
Identify which mechanism happened before describing scope.

🌉
The Cross-Chain Blind Spot

A native-chain freeze doesn't automatically reach every bridged copy.

Risk
A reported freeze assumed to block the asset everywhere.

Signal
Bridged copies can carry the mechanism under different control.

Response
Run the topology questions before reporting a freeze as complete.

Evidence and Methodology

Primary sources

The Huione/USDH quotes, both issuers' terms, and the GENIUS Act text were checked directly against the primary documents below on 30 August 2026, and the issuer terms, Circle's Access Denial Policy and the GENIUS Act implementation status were rechecked on 6 and 28 December 2026, and Tether's Ethereum USDT contract source and the Bank of England final policy statement were read on 30 December 2026, not against secondary summaries alone, except where a specific entry says otherwise. Where a fact rests only on secondary corroboration, that's stated in the text at the point it's used.

- FinCEN, Special Measure Regarding Huione Group, as a Foreign Financial Institution of Primary Money Laundering Concern (Notice of Proposed Rulemaking), 90 FR 18934, 5 May 2025.

- Circle, USDC Terms of Use, version dated 12 December 2025 retrieved 30 August 2026; the live page now reads "Last Updated: October 15, 2026" and the quoted clauses were re-read against it on 6 December and again on 28 December 2026 (the page still reads "Last Updated: October 15, 2026").

- Tether, USDT Terms of Service, retrieved 30 August 2026 and re-read on 6 and 28 December 2026 (the page reads "Last updated: February 26, 2026"; the quoted clauses are unchanged).

- GENIUS Act (Guiding and Establishing National Innovation for U.S. Stablecoins Act), Public Law 119-27, 18 July 2025.

- Circle (stablecoin-evm repository), Token Design documentation, accessed 30 August 2026.

- FinCrimeRadar, Stablecoin Financial Crime: Unhosted Wallets, P2P Transfers and the Visibility Gap, cross-referenced for the token-topology questions and the FATF/Circle bridged-token sourcing behind them, not independently re-verified in this guide.

- FinCrimeRadar, Systemic Stablecoins: The Joint Bank of England and FCA Regime, cross-referenced for the failure-and-resolution material, not duplicated in this guide.

- Circle, Stablecoin Access Denial Policy, fetched and checked directly 30 August 2026 and re-read on 28 December 2026 (the PDF's embedded title reads "Public - Dec 2026"; the text itself carries no date), confirmed as the document Circle's own USDC Terms hyperlink to for its "blocklisting policy" reference.

- FinCEN, Imposition of Special Measure Regarding Huione Group, as a Foreign Financial Institution of Primary Money Laundering Concern (Final Rule), 90 FR [pagination not separately recorded], 16 October 2025, checked directly to confirm the anonymised-body/named-footnote pattern and the $29 million figure carry through unchanged from the proposed rule.

- Department of the Treasury, GENIUS Act Regulations on Payment Stablecoin Issuance, Offer, and Sale (Proposed Rule), 91 FR 53368, 18 August 2026, checked directly to confirm it is headed "Proposed Rules," not a final rule.

- Office of the Comptroller of the Currency, Implementing the GENIUS Act for the Issuance of Stablecoins by Entities Subject to the Jurisdiction of the OCC (Final Rule), 91 FR 67000, 23 October 2026, effective 18 January 2027.

- Federal Deposit Insurance Corporation, Approval Requirements for Issuance of Payment Stablecoins by Subsidiaries of FDIC-Supervised Insured Depository Institutions and GENIUS Act Requirements and Standards for FDIC-Supervised Permitted Payment Stablecoin Issuers and Insured Depository Institutions (Final Rule), 91 FR 82356, 14 December 2026, effective 18 January 2027. Read on 28 December 2026 for its effective date and its statement that the Act will become effective on 18 January 2027.

- Tether USDT (Ethereum) contract 0xdAC17F958D2ee523a2206206994597C13D831ec7, verified source file TetherToken.sol as published by the Sourcify repository, read on 30 December 2026 (functions addBlackList, removeBlackList and destroyBlackFunds). sourcify.dev

- Bank of England, Final sterling-denominated systemic stablecoins policy statement and Code of Practice, 15 December 2026, read directly on 30 December 2026 (final policy; final Code text published; the Bank will formally make the Code only once the enabling powers are in force).

Secondary-sourced, not independently verified this session: the New York bankruptcy court's Multichain Foundation blacklist order (The Block, 31 October 2025); the disputed Zama pool freeze (CCN, June 2026); and public statements attributed to Circle's CEO on Circle's and Tether's relative freezing patterns (reported April 2026).

Continue Reading

Related topics

- Systemic Stablecoins: The Joint Bank of England and FCA Regime, the regulatory recognition regime that determines which authority basis actually applies to a given issuer.

- Stablecoin Financial Crime: Unhosted Wallets, P2P Transfers and the Visibility Gap, the full lifecycle visibility-gap map this guide's own token-topology question is one piece of.

- A7A5: How a Stablecoin Became Sanctions Evasion Infrastructure, a worked case of the sanctions designation that can trigger exactly the freeze mechanisms catalogued here.

The Actual Skill

Name the mechanism, not the metaphor.

"Freeze" is a convenient word and a genuinely imprecise one. Several different actors, under several different legal and contractual bases, can each do something a headline would call "freezing" a stablecoin, using one of a handful of underlying mechanisms, and a structural limitation can defeat any of them regardless. Telling the mechanism, the authority behind it, and the limits on both apart is most of what separates a useful case note from a misleading one.

← Back

A7A5

5 of 6

Next →

Guide 1

Contents

Primer
Mechanisms, Authority, Structure
Huione / USDH Case Study
01 · The Wrong Layer
Not Failure & Resolution
02 · The Unfinished Mandate
Cross-Chain Limits
Knowledge Check
FAQ
At a Glance
Related Topics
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
