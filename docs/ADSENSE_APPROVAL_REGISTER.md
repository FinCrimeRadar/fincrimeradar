# AdSense catalogue approval register

Status: assessment, not an approval. Prepared by Claude Code on 29 December 2026 against `main` at `2c9afabd35285ea09b62cfe9eea1d37ba052198f`, plus the corrections in PR 69. No human editorial approval is recorded here, no review date is recorded for any page, no page is made advertising eligible, and AdSense resubmission stays on HOLD. Every row is a recommendation.

The reading pack for the 28 candidates, with source evidence, ledger assessment, independent review outcome and concerns per page, is `docs/ADSENSE_FOUNDER_REVIEW_PACK.md`. The Customer Risk Score external review package is `docs/review-queue/customer-risk-score-decision-framework-external-review-package.md`.

Founder decision recorded in the PR 69 brief of 29 December 2026: the ten-page tranche below is accepted **for founder reading only**. That is not an approval of any page. `supporters.html` stays indexable and permanently advertising-ineligible.

## Update, 30 December 2026 (status notes only, no row or approval evidence changed)

The header above and the rows below record the position on 29 December 2026 and are preserved as written. Changes since then, each recorded elsewhere with its evidence:

- Named founder approvals: ten pages now carry a named, dated founder approval in `data/content_manifest.json` (`approved_by`, `date_reviewed`, `review_evidence`): The Invisible Bank (20 December 2026, post-publication confirmation 30 December) and nine tranche pages on 30 December 2026. 53 of the 63 indexable articles have none. The approval evidence is held in the manifest, `docs/FOUNDER_FINAL_DECISION_SHEET.md`, `docs/review-queue/hold-closure-batch-2026-12-30.md` and BACKLOG, and is not reproduced or altered here. An approval is not eligibility: every `adsense_eligible` flag remains false and AdSense stays on HOLD.
- Source gate: the seven pages that had fewer than three authoritative sources (adverse media, crypto part 6, false positive playbook, fraud red flags, screening alerts, shadow fleet part 2, why stablecoins) each gained verified primary sources with ledger entries on 30 December 2026. The validator now reports three `editorial.sources` warnings (certifications-dilemma, screening-algorithm-tuning-guide, synthetic-identity-device-network-guide), all attributable to the validator's host classification rule, which does not recognise the certification bodies, OpenSanctions, arXiv or the Federal Reserve hosts as authoritative (see BACKLOG).
- The five `changes_required` pages (A7A5, Annex 1 firms, Freezing a Stablecoin, Transaction Monitoring guide, Why Stablecoins) each have a prepared external review package in `docs/review-queue/<page>-external-review-package.md`. None has been reviewed; the outcome tables are blank and only the founder records a reviewer and verdict. Annex 1 carries organisational authorship (FinCrimeRadar) by design; no personal byline is required or added.
- Why Stablecoins now counts three authoritative sources (the Bank of England policy statement, the joint approach and the FDIC final rule); its `changes_required` status is unchanged.

## What this assessment did and did not do

The brief asked for a full editorial read of all 73 indexable pages. That was not achieved to word-for-word depth, and this register does not claim it. What was done:

1. Every page: manifest and validator facts (page type, authoritative, secondary and internal source counts), ledger status counts, structure and heading digest, a cross-page paragraph duplication scan (no article shares more than about 6 percent of its paragraph text with another page), time-sensitivity density, the page's own published disclosures of uncited claims, and a browser check of all 73 pages at 1280 and 390 pixels (no JavaScript errors, no horizontal overflow, H1 visible on every page).
2. Selected pages, claim by claim against primary sources: the corrections listed below and the pages named in the validator warning list. Prose quality was sampled on the Information Sharing guide, The Invisible Bank, the TM guide and the Sanctions guide; the sample read as practitioner writing.
3. No page was read in full in this pass. A founder read of each tranche 1 page is still required before approval.

Hard gate for every article: at least 3 authoritative sources by the validator's host classification, an `article` page type, a named author, no `changes_required` regulatory status, and no published disclosure that a material claim is uncited or unrechecked. Host policy as of PR 69: psr.org.uk, ico.org.uk, ofcom.org.uk and rechtspraak.nl (and their subdomains) count as authoritative. Issuer and software-project documentation is primary evidence for its own products, prices and capabilities, but commercial sites are not classified as regulatory authorities and do not count toward the gate.

## Summary

| Group | Count |
| --- | --- |
| Indexable pages in the sitemap | 73 |
| Articles | 63 |
| Articles recommended APPROVE (tranche 1: 10, tranche 2: 18) | 28 |
| Articles recommended REPAIR | 35 |
| Articles recommended NOINDEX | 0 |
| Utility, navigation and legal pages (permanently ad-ineligible, all stay indexable) | 10 |

## First tranche: accepted for founder reading only

These 10 articles pass the gate, carry the cleanest disclosure record and are the least time-sensitive. Reading them is the next step. Approval means the founder reads each page, records a named approval and review date in `data/content_manifest.json`, and separately decides whether to enable advertising. None of that has happened.

| Page | Words | Authoritative / secondary | Why it is in tranche 1 |
| --- | --- | --- | --- |
| /aml-guide-part1.html | 4607 | 17 / 0 | 17 authoritative sources and 43 verified ledger entries; the core UK legal framework reference. Time-sensitive reforms are labelled. |
| /customer-risk-score-decision-framework.html | 10637 | 8 / 0 | original governance framework, 8 authoritative sources, 35 verified ledger entries, no retained-as-estimate entries. UNRESOLVED: an external review brief exists but no outcome is recorded in docs/review-queue, BACKLOG.md or the commit history, so a human review is still needed before approval. |
| /e-commerce-fraud-system-guide.html | 5836 | 8 / 2 | original evidence-relay method with three worked decisions, 8 authoritative sources; design pack and independent review record in docs/review-queue. |
| /failure-to-prevent-fraud-evidence-essay.html | 5763 | 8 / 0 | Evidence Essay on s199 ECCTA, 8 authoritative sources, 18 verified entries, competing interpretations set out. |
| /financial-crime-control-testing-framework.html | 9137 | 9 / 0 | original proof-chain method, 9 authoritative sources, 46 verified ledger entries. The independent review result recorded in docs/review-queue is PASS (Codex, 1 November 2026, no unresolved material finding; the file says it does not authorise publication). |
| /financial-crime-information-sharing-guide.html | 9494 | 14 / 0 | 11 authoritative sources, 30 verified entries, uncertainty stated openly. Two ICO pages it relies on are marked under review. |
| /gambling-white-label-blind-spot-guide.html | 4621 | 11 / 0 | 11 authoritative sources, UKGC investigations worked through, two judgement calls. |
| /money-mule-or-victim-case-file.html | 2016 | 6 / 3 | Case File format with staged evidence disclosure and five competing hypotheses; 6 authoritative sources. Format is still experimental per the Methodology page. |
| /scam-compound-money-laundering-guide.html | 7462 | 12 / 5 | 12 authoritative sources, nine-node typology with worked scenarios, 20 verified entries; long (7,462 words) but structured. |
| /the-invisible-bank-guide.html | 7279 | 8 / 0 | the only page with a recorded human approval and external review PASS (20 December 2026, PR 54); 8 authoritative sources. Also: no ledger entries; human approval and external review recorded 20 December 2026 (PR 54). |

Conditions before approval: (a) founder read and named approval per page; (b) **external review outcomes**: the Financial Crime Control Testing framework has a recorded independent review result (PASS, Codex, 1 November 2026, in `docs/review-queue/financial-crime-control-testing-external-review-brief.md`, which states it does not authorise publication). The Customer Risk Score framework has an external review brief but **no recorded outcome** in `docs/review-queue`, `BACKLOG.md` or the commit history, so that outcome remains unresolved and needs a human review (CLAUDE.md section 7), which this assessment cannot supply or invent; (c) the Money Mule or Victim Case File uses a format the Methodology page calls experimental; (d) every regulatory page needs its CLAUDE.md section 7 external review status confirmed.

## Full register: articles

Columns: recommendation, tranche (1 = founder reading first, 2 = approve later after the stated condition, - = repair first), authoritative and secondary source counts, ledger entries (verified / retained-as-estimate / removed), reason. "Founder approval" is not recorded for any page.

| Page | Rec | Tier | Words | A / S | Ledger (verified / estimate / removed) | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| /aml-guide-part1.html | APPROVE | 1 | 4607 | 17 / 0 | 40 / 0 / 3 | Recommended for tranche 1: 17 authoritative sources and 43 verified ledger entries; the core UK legal framework reference. Time-sensitive reforms are labelled. |
| /customer-risk-score-decision-framework.html | APPROVE | 1 | 10637 | 8 / 0 | 35 / 0 / 0 | Recommended for tranche 1: original governance framework, 8 authoritative sources, 35 verified ledger entries, no retained-as-estimate entries. UNRESOLVED: an external review brief exists but no outcome is recorded in docs/review-queue, BACKLOG.md or the commit history, so a human review is still needed before approval. |
| /e-commerce-fraud-system-guide.html | APPROVE | 1 | 5836 | 8 / 2 | 14 / 0 / 0 | Recommended for tranche 1: original evidence-relay method with three worked decisions, 8 authoritative sources; design pack and independent review record in docs/review-queue. |
| /failure-to-prevent-fraud-evidence-essay.html | APPROVE | 1 | 5763 | 8 / 0 | 18 / 0 / 0 | Recommended for tranche 1: Evidence Essay on s199 ECCTA, 8 authoritative sources, 18 verified entries, competing interpretations set out. |
| /financial-crime-control-testing-framework.html | APPROVE | 1 | 9137 | 9 / 0 | 46 / 0 / 0 | Recommended for tranche 1: original proof-chain method, 9 authoritative sources, 46 verified ledger entries. The independent review result recorded in docs/review-queue is PASS (Codex, 1 November 2026, no unresolved material finding; the file says it does not authorise publication). |
| /financial-crime-information-sharing-guide.html | APPROVE | 1 | 9494 | 14 / 0 | 30 / 0 / 0 | Recommended for tranche 1: 11 authoritative sources, 30 verified entries, uncertainty stated openly. Two ICO pages it relies on are marked under review. |
| /gambling-white-label-blind-spot-guide.html | APPROVE | 1 | 4621 | 11 / 0 | 11 / 0 / 0 | Recommended for tranche 1: 11 authoritative sources, UKGC investigations worked through, two judgement calls. |
| /money-mule-or-victim-case-file.html | APPROVE | 1 | 2016 | 6 / 3 | 12 / 0 / 0 | Recommended for tranche 1: Case File format with staged evidence disclosure and five competing hypotheses; 6 authoritative sources. Format is still experimental per the Methodology page. |
| /scam-compound-money-laundering-guide.html | APPROVE | 1 | 7462 | 12 / 5 | 20 / 0 / 0 | Recommended for tranche 1: 12 authoritative sources, nine-node typology with worked scenarios, 20 verified entries; long (7,462 words) but structured. |
| /the-invisible-bank-guide.html | APPROVE | 1 | 7279 | 8 / 0 | 0 / 0 / 0 | Recommended for tranche 1: the only page with a recorded human approval and external review PASS (20 December 2026, PR 54); 8 authoritative sources. Also: no ledger entries; human approval and external review recorded 20 December 2026 (PR 54). |
| /ai-agent-transaction-guide.html | APPROVE | 2 | 3239 | 5 / 4 | 10 / 1 / 0 | Tier 2. 5 authoritative sources. Liability analysis for AI agent payments is explicitly unsettled in the guide; needs external review of the regulatory framing. Also: 1 retained-as-estimate ledger entries. |
| /aml-guide-part2.html | APPROVE | 2 | 4494 | 10 / 0 | 9 / 2 / 0 | Tier 2. 10 authoritative sources; confirm the retained-as-estimate entries are labelled on the page. Also: 2 retained-as-estimate ledger entries. |
| /app-scam-decision-framework.html | APPROVE | 2 | 3851 | 11 / 2 | 13 / 0 / 0 | Tier 2. 11 authoritative sources now that psr.org.uk counts. Original framework with careful caveats; the PSR reimbursement points were corrected in PR 68 and need the section 7 external review. |
| /classification-asymmetry-guide.html | APPROVE | 2 | 4694 | 3 / 2 | 5 / 0 / 0 | Tier 2. Exactly 3 authoritative sources; the argument leans on one granted US patent and needs a second primary source for the fraud versus AML claims. |
| /crypto-travel-rule-sunrise-guide.html | APPROVE | 2 | 3210 | 7 / 2 | 8 / 1 / 1 | Tier 2. Time-sensitive (EU and UK Travel Rule sunrise) with 3 unconfirmed flags on the page; recheck before approval. Also: 1 retained-as-estimate ledger entries. |
| /deepfake-onboarding-guide.html | APPROVE | 2 | 2735 | 3 / 1 | 5 / 0 / 0 | Tier 2. 3 authoritative sources now that rechtspraak.nl counts. The ABN AMRO facts were checked against the Rechtspraak release and DutchNews and match; confirm the DSIT statements. |
| /digital-identity-cdd-intelligence-brief.html | APPROVE | 2 | 3215 | 9 / 0 | 13 / 0 / 0 | Tier 2. 9 authoritative sources, 13 verified entries, intelligence brief with dated status; strong candidate for tranche 2 after a recency check. |
| /fatf-recommendation-16-intelligence-brief.html | APPROVE | 2 | 4146 | 5 / 3 | 8 / 0 / 0 | Tier 2. Time-sensitive (highest density of dated and draft statements in the catalogue); 3 unconfirmed flags; confirm standard versus draft guidance status. |
| /investment-scam-investigation-handbook.html | APPROVE | 2 | 7673 | 7 / 3 | 9 / 0 / 0 | Tier 2. 6 authoritative sources; 3 unconfirmed flags to clear. |
| /learn.html | APPROVE | 2 | 3780 | 10 / 1 | 13 / 0 / 0 | Tier 2. Introductory page, 10 authoritative sources; overlaps with the screening guides, so confirm it adds practitioner value over them. |
| /mlro-handbook-part2.html | APPROVE | 2 | 2235 | 6 / 0 | 6 / 0 / 0 | Tier 2. 6 authoritative sources, no disclosure gaps; part 1 is the weaker half of the pair. |
| /money-mule-financial-crime-networks-handbook.html | APPROVE | 2 | 3691 | 4 / 3 | 7 / 0 / 0 | Tier 2. 4 authoritative sources now that psr.org.uk counts. Content corrected in PR 68; needs the section 7 external review of the corrected PSR and APP statements. |
| /perpetual-kyc-framework-guide.html | APPROVE | 2 | 3256 | 3 / 0 | 5 / 0 / 0 | Tier 2. Exactly 3 authoritative sources; built on the FCA 8 April 2026 review. |
| /private-markets-financial-crime-investigation-handbook.html | APPROVE | 2 | 4676 | 7 / 0 | 12 / 0 / 1 | Tier 2. 7 authoritative sources, 31 FAQ items (review for padding), composite case. |
| /shadow-fleet-guide-part1.html | APPROVE | 2 | 3992 | 9 / 7 | 17 / 0 / 0 | Tier 2. 9 authoritative sources, one unconfirmed flag; depends on the A7A5 and Part 2 caveats staying consistent. |
| /source-of-wealth-investigation-handbook.html | APPROVE | 2 | 2757 | 3 / 0 | 3 / 2 / 0 | Tier 2. Exactly 3 authoritative sources, retained-as-estimate entries and 3 unconfirmed flags; clear before approval. Also: 2 retained-as-estimate ledger entries. |
| /stablecoin-financial-crime-guide.html | APPROVE | 2 | 4820 | 3 / 1 | 16 / 0 / 0 | Tier 2. 3 authoritative sources; stablecoin facts are time-sensitive. |
| /stablecoin-series-guide-1.html | APPROVE | 2 | 12491 | 7 / 0 | 44 / 3 / 1 | Tier 2. 12,491 words, 7 authoritative sources, 48 ledger entries; consider splitting for usability; check against the 15 December 2026 Bank of England and FCA positions. Also: 3 retained-as-estimate ledger entries. |
| /a7a5-sanctions-evasion-guide.html | REPAIR | - | 4738 | 16 / 4 | 18 / 0 / 0 | Regulatory review status is changes_required. The A7A5 list-status claims rest on dated list checks that were repeated by one method, not independently re-downloaded. Also: regulatory review status changes_required. |
| /adverse-media-intelligence-guide.html | REPAIR | - | 2456 | 2 / 0 | 2 / 0 / 1 | 2 authoritative sources (needs 3). In this review the unsupported vendor percentages and the 95 percent hero tile were removed and AMLA's timeline is cited directly; the FATF Recommendation 12 statement is still unrechecked at the primary source. |
| /aml-guide-part3.html | REPAIR | - | 4178 | 6 / 0 | 13 / 2 / 2 | Page discloses uncited material claims: FCA enforcement totals, HM Treasury single supervisor statement, s166 FSMA and SMF17 scope. Also: 2 retained-as-estimate ledger entries. |
| /annex-1-firms-aml-blind-spot-guide.html | REPAIR | - | 2686 | 11 / 0 | 10 / 0 / 0 | Regulatory review status is changes_required, and the page has no visible author byline in the body (validator warning). Also: regulatory review status changes_required. |
| /certifications-dilemma.html | REPAIR | - | 4091 | 0 / 20 | 43 / 5 / 0 | 0 authoritative sources, so the 3 source gate fails. Prices and rules come from the issuing bodies, which is primary evidence for the issuers' own products and prices but does not count toward the gate, and the page needs at least 3 regulator or legislation sources for its regulatory statements. ABA CRCM terms could not be checked (aba.com blocks automated fetches). Also: 5 retained-as-estimate ledger entries. |
| /crypto-guide-part1.html | REPAIR | - | 2250 | 5 / 0 | 3 / 1 / 0 | Page discloses uncited material claims: FCA perimeter consultation and the FSMA authorisation timetable. Also: 1 retained-as-estimate ledger entries. |
| /crypto-guide-part2.html | REPAIR | - | 2402 | 4 / 0 | 5 / 0 / 0 | FSMA Cryptoassets Regulations 2026 points not re-read; SYSC now cited to FCA PS26/13 (PR 68 final). |
| /crypto-guide-part3.html | REPAIR | - | 2210 | 3 / 0 | 3 / 2 / 0 | Worked decision and sourcing were added in PR 68 and have not had external review; 3 authoritative sources, retained-as-estimate entries remain. Also: 2 retained-as-estimate ledger entries. |
| /crypto-guide-part4.html | REPAIR | - | 1789 | 4 / 0 | 5 / 0 / 0 | Page discloses uncited material claims: July and May 2026 OFAC wallet designations and how OFAC adds addresses. |
| /crypto-guide-part5.html | REPAIR | - | 2289 | 4 / 0 | 3 / 1 / 0 | POCA defence wording was qualified in PR 68 (defence where required, subject to statutory exemptions and exceptions). Needs the external statutory review under CLAUDE.md section 7 before approval. Also: 1 retained-as-estimate ledger entries. |
| /crypto-guide-part6.html | REPAIR | - | 1922 | 2 / 1 | 3 / 1 / 0 | 2 authoritative sources (needs 3). Technical wallet-screening reasoning is original; add one regulator source (OFAC or OFSI guidance). Also: 1 retained-as-estimate ledger entries. |
| /de-risking-judgement-call.html | REPAIR | - | 10394 | 14 / 1 | 38 / 6 / 0 | Hold for the external adversarial review. Six open legal points are published as unresolved and held as retained-as-estimate; no review outcome is recorded. Also: 6 retained-as-estimate ledger entries. |
| /false-positive-playbook.html | REPAIR | - | 2291 | 2 / 0 | 2 / 1 / 0 | 2 authoritative sources (needs 3). Scenario content is strong; add one primary source. Also: 1 retained-as-estimate ledger entries. |
| /fatf-guide-part1.html | REPAIR | - | 6750 | 6 / 0 | 8 / 0 / 1 | Page discloses that FATF Recommendation content and grey-listing statements were not rechecked at source (FATF site blocks non-interactive fetches). |
| /fatf-guide-part2.html | REPAIR | - | 3875 | 4 / 0 | 6 / 0 / 2 | Lists were rechecked against the 30 October 2026 FATF publications in this review. Narrative of the June plenary and the delisting process descriptions remain unrechecked. |
| /fraud-investigation-playbook.html | REPAIR | - | 4180 | 5 / 0 | 3 / 0 / 0 | Page discloses that the DAML stages and typologies are the guide's analysis or not rechecked. |
| /fraud-red-flags-guide.html | REPAIR | - | 2465 | 2 / 2 | 4 / 0 / 0 | 2 authoritative sources (needs 3) now that the PSR host counts. PS24/7 date and APP statistics were corrected in PR 68; add one more regulator or legislation source. |
| /freezing-a-stablecoin-guide.html | REPAIR | - | 6668 | 6 / 4 | 10 / 1 / 0 | Regulatory review status is changes_required. Time-sensitive stablecoin terms and the Huione and USDH facts need a current recheck. Also: regulatory review status changes_required; 1 retained-as-estimate ledger entries. |
| /kyc-onboarding-dilemma.html | REPAIR | - | 5136 | 5 / 0 | 10 / 0 / 3 | Monzo fine, FATF 25 percent interpretive note and UKFIU terrorist financing defence material remain uncited. |
| /mlro-handbook-part1.html | REPAIR | - | 2867 | 4 / 0 | 22 / 2 / 0 | Page discloses that the FCA approval-process statements were not matched passage by passage. Also: 2 retained-as-estimate ledger entries. |
| /pep-guide-part1.html | REPAIR | - | 3655 | 4 / 0 | 10 / 2 / 0 | FATF definitions and 1MDB DOJ figures uncited; FCA review and Obiang release were read directly in PR 68. Also: 2 retained-as-estimate ledger entries. |
| /pep-guide-part2.html | REPAIR | - | 2870 | 4 / 0 | 6 / 0 / 1 | Approval tiers are the guide's own practical guidance; tipping-off and earlier MLRO sign-off statements not rechecked. |
| /pep-guide-part3.html | REPAIR | - | 2659 | 4 / 0 | 7 / 0 / 0 | Danske and Raiffeisen scenarios rest on company press releases and are labelled illustrative; PEP database and MLRO approval points uncited. |
| /sanctions-compliance-guide.html | REPAIR | - | 2748 | 5 / 0 | 6 / 3 / 0 | OFAC 50 Percent Rule now cited (FAQ 399, this review). The OFAC blocking scope and the UK general prohibition test remain uncited. Also: 3 retained-as-estimate ledger entries. |
| /sar-guide-part1.html | REPAIR | - | 3609 | 12 / 0 | 11 / 0 / 0 | FCA defensive reporting guidance uncited (Handbook page not machine readable). |
| /sar-guide-part2.html | REPAIR | - | 2499 | 4 / 0 | 3 / 0 / 0 | Negative proposition on UK cash reporting thresholds stays uncited; low risk. |
| /sar-guide-part3.html | REPAIR | - | 2548 | 5 / 0 | 4 / 0 / 1 | Terrorism Act s21A attribution corrected this review. ECCTA s183 and NCA information powers still uncited. |
| /screening-alerts-guide.html | REPAIR | - | 4049 | 2 / 0 | 7 / 7 / 0 | 2 authoritative sources (needs 3). Worked numbers are labelled illustrative and are fine; add one primary source for the screening-obligation statements. Also: 7 retained-as-estimate ledger entries. |
| /screening-algorithm-tuning-guide.html | REPAIR | - | 4201 | 0 / 9 | 9 / 0 / 0 | 0 authoritative sources, so the 3 source gate fails. OpenSanctions documentation, GitHub and arXiv are primary evidence for the software's own capabilities and are cited as such, but they do not count toward the gate; add regulator sources for the compliance assertions. One citation error was fixed in this review and the Figure 1 case was confirmed. |
| /shadow-fleet-guide-part2.html | REPAIR | - | 3307 | 1 / 9 | 10 / 1 / 0 | 1 authoritative source. Several figures rest on S&P, Lloyd's List and secondary reporting that could not be re-located; the Seaguard case rests on Ukrainian and campaign sources. Keep qualified or add primary sources. Also: 1 retained-as-estimate ledger entries. |
| /synthetic-identity-device-network-guide.html | REPAIR | - | 3043 | 1 / 2 | 3 / 1 / 0 | 1 authoritative source. Device and network patterns are the guide's own analysis and say so; add primary sources for the identity-fraud statements. Also: 1 retained-as-estimate ledger entries. |
| /systemic-stablecoins-guide.html | REPAIR | - | 5686 | 9 / 0 | 22 / 0 / 0 | Rewritten on 29 December 2026 to the Bank of England final policy statement of 15 December 2026 (PR 68). The reading of final policy versus not-yet-made Code, trust-power dependency and redemption exceptions needs the external review under CLAUDE.md section 7 before approval. The Code is not yet in force, so the page is time-sensitive. |
| /tm-guide.html | REPAIR | - | 4800 | 8 / 0 | 7 / 7 / 0 | Regulatory review status is changes_required. Industry statistics are labelled as estimates; the Canaccord consent order detail needs a recheck against the primary notice. Also: regulatory review status changes_required; 7 retained-as-estimate ledger entries. |
| /ubo-investigation-handbook.html | REPAIR | - | 2733 | 5 / 0 | 4 / 2 / 2 | Open Ownership analysis, FATF threshold statements, CJEU ruling and Directive 2024/1640 transposition date uncited. Also: 2 retained-as-estimate ledger entries. |
| /why-stablecoins-compliance-priority-guide.html | REPAIR | - | 3980 | 2 / 4 | 5 / 1 / 2 | Regulatory review status is changes_required and 2 authoritative sources are counted (needs 3). The Bank of England position moved on 15 December 2026 and the hub was updated in PR 68, so it needs a fresh read. Also: regulatory review status changes_required; 1 retained-as-estimate ledger entries. |

## Full register: utility, navigation and legal pages

These page types are never advertising eligible under the validator and stay that way. They are indexable utility pages, not articles.

| Page | Recommendation | Words | Note |
| --- | --- | --- | --- |
| / | APPROVE as indexable utility, never ad-eligible | 790 | Home, navigation, 790 words. |
| /about.html | APPROVE as indexable utility, never ad-eligible | 1000 | About, navigation, 1000 words. |
| /contact.html | APPROVE as indexable utility, never ad-eligible | 171 | Contact, utility, 171 words. |
| /editorial-standards.html | APPROVE as indexable utility, never ad-eligible | 555 | Policy, navigation, 555 words. |
| /fincrime-week.html | APPROVE as indexable utility, never ad-eligible | 28374 | Weekly digest hub, navigation, 28374 words. |
| /knowledge.html | APPROVE as indexable utility, never ad-eligible | 2387 | Knowledge Hub index, navigation, 2387 words. |
| /methodology.html | APPROVE as indexable utility, never ad-eligible | 976 | Policy, navigation, 976 words. |
| /privacy.html | APPROVE as indexable utility, never ad-eligible | 1673 | Legal, 1673 words. |
| /supporters.html | APPROVE as indexable utility, never ad-eligible | 210 | Supporters, utility, 210 words. Stays indexable and advertising-ineligible by founder decision. |
| /terms.html | APPROVE as indexable utility, never ad-eligible | 940 | Legal, 940 words. |

Outside the 73: 20 pages are not in the sitemap (17 archives, 2 tools, 1 incomplete) and are not assessed here. `scenario-lab.html` still has no H1, a known validator warning.

## Repairs made in PR 69

1. Validator sources section: the best-evidenced qualifying heading is used, headings that merely start with Source no longer count, and a singular "Source" or "Reference" heading now ends at the next heading of any level so list items under later sibling headings are never attributed to it (reproduced false positive). A plural Sources heading still owns its own subheadings. The 3 source threshold is unchanged. Regression tests cover each case.
2. Authoritative hosts: psr.org.uk, ico.org.uk, ofcom.org.uk and rechtspraak.nl, including legitimate subdomains, with tests for lookalike, suffix, hyphen, path and userinfo hosts, and a test that commercial sites stay secondary.
3. Screening algorithm tuning guide: the arXiv 2603.11051 citation gave the wrong title and an author who is not on the paper; corrected. The Khalid Mehmood case and the 0.98 score were confirmed in Figure 1.
4. Adverse media guide: the 85 to 95 percent and 90 percent vendor estimates, the 95 percent hero tile and the unsupported AMLA false-positive flag claim were removed from the article (the ledger claim stays as unverifiable-remove so its ID is preserved). AMLA's own About AMLA page is cited directly: legal existence since 26 June 2024, operations from summer 2025, direct supervision during 2028.
5. SAR guide part 3: Terrorism Act 2000 s21A is stated with its three conditions, the as-soon-as-practicable disclosure to a constable or nominated officer, and its exceptions (reasonable excuse, privileged circumstances for legal and relevant professional advisers and their support staff, approved guidance), and is cited to legislation.gov.uk.
6. Sanctions compliance guide: the OFAC 50 Percent Rule statement uses "blocked persons", includes indirect ownership, and is cited to OFAC FAQs 399 and 401.
7. FATF guide part 2 and KYC onboarding dilemma: lists compared with the FATF publications of 30 October 2026 (same three call for action jurisdictions, same 22 under increased monitoring; Lebanon monitored, Libya on neither list).
8. Methodology page: ledger statistics synchronised to 1,028 entries: 953 verified, 54 retained as estimates (after the 29 December 2026 NCA SARs refresh moved one claim from estimate to verified), 0 needing review, 21 removed.

9. SAR guide part 3: the s21A(5A) support-staff exception now states its three cumulative conditions (employed by or in partnership with the adviser to provide assistance or support; information comes to the person in connection with that support; information came to the adviser in privileged circumstances).
10. APP scam decision framework: the PSR roadmap timetable was stale. The PSR now states a January 2027 consultation and a July 2027 decision with revised legal directions; the page and ledger said December 2026 and May 2027. Corrected, claim ID preserved.

Checked and found accurate, no change: the Deepfake onboarding guide ABN AMRO facts and the International Group of P&I Clubs figure of 12 member clubs.

## Items that still need the founder or an external reviewer

- Customer Risk Score framework: no external review outcome is recorded; a human review is needed before approval.
- External adversarial review (CLAUDE.md section 7) is not recorded for any page except The Invisible Bank, the E-commerce Fraud guide and the Control Testing framework. Priority pages: systemic stablecoins, crypto parts 3 and 5, de-risking, the corrected PSR statements on the app scam and money mule pages.
- Two ledger quality items remain from the backlog: about 35 non-stablecoin claim texts still carry drafting language, and the Taylor Wessing commentary stays retained-as-estimate.
- 62 pages have no recorded review date. None was invented.

## Update, 31 December 2026: PR 88 review outcome and next tranche (no row or earlier note changed)

### Scoped external review behind PR 88

ChatGPT's independent review of 30 December 2026, run by the founder outside Claude Code, was scoped and conditional. It did not reproduce every historical data snapshot or download every sanctions list. Verdicts below are on the pages **as they stood before the corrections**.

| Page | Verdict recorded | Since then | Manifest status |
| --- | --- | --- | --- |
| A7A5 | HOLD, Critical | Corrected in PR 88 | changes_required |
| Transaction Monitoring | HOLD, High | Corrected in PR 88 | changes_required |
| Freezing a Stablecoin | HOLD, High | Corrected in PR 88 | changes_required |
| Annex 1 firms | HOLD, minor corrections | Corrected in PR 88 | changes_required |
| Why Stablecoins | CONDITIONAL PASS, minor refinements | Refined in PR 88 | changes_required |

A second scoped review the same day produced the follow-up corrections in commit `ce1981c`.

**Merged head `6b65c06`: scoped PASS**, with one minor AML Part 2 refinement (naming the regulation 40(2)(c) and (d) records, done in PR 89). Reported by the founder in chat on 31 December 2026 from an external review; reviewer, tool and review time were not supplied and are not recorded. It is a scoped outcome. It is not a whole page verdict on any page and not founder approval, so the manifest statuses below are unchanged. BACKLOG's earlier statement that the follow-up claims awaited review describes the position before this report.

A verified ledger entry confirms one claim against its source. It is not a page verdict, a regulatory approval or a founder approval. The 30 December note above saying none of the five packages had been reviewed described the position before this review; the packages' own outcome tables remain blank for the founder to complete.

Manifest `review_evidence` wording was clarified on 31 December: statements written before the founder's later authorisation now read in the past tense. No status, date, name or verdict changed.

Position: 63 indexable articles, 10 founder approvals, 53 without, five `changes_required`, zero regulatory blockers, every page advertising ineligible.

**PR 89 at `bdf4e4b`: CONDITIONAL PASS**, reported by the founder on 31 December 2026 (reviewer and time not supplied). The regulation 40 wording and its ledger claim pass external review, as does the timed GA withdrawal evidence. This is not a whole page approval of AML Part 2 and not founder approval.

**PR 89 at `c791ad9`: scoped PASS for the completed diagnostic work**, reported by the founder on 31 December 2026 (reviewer and time not supplied). Not a whole page or founder approval. The live CMP investigation is deferred until advertising activation; Funding Choices removal proceeds in a separate PR.

**Final consolidation, 31 December 2026:** PR 90 targets `main` and carries all of PR 89. PR 89 is not merged separately and is to be recorded as incorporated after production verification. No page approval or eligibility changed.

**Analytics withdrawal defect, 31 December 2026:** found during consent verification, treated as a release blocker, fixed in PR 90 and still present on production until it is deployed. Evidence: `docs/evidence/analytics-withdrawal-2026-12-31.md`. It affects the earlier withdrawal evidence pass, which covered only pages open longer than about five seconds.

### Next founder reading tranche (8 pages, a reading order, not approvals)

Only the first has a page level review on record. For the others, the founder needs a review outcome, or must expressly accept narrower evidence, before regulatory approval.

| Order | Page | Review on record | Before a decision |
| --- | --- | --- | --- |
| 1 | /digital-identity-cdd-intelligence-brief.html | Page level PASS, ChatGPT, 30 December 2026, head `3460663`. Only change since is the font stylesheet link | Founder read; 7 ledger entries fall due for review before 31 March 2027 |
| 2 | /mlro-handbook-part2.html | None at page level | External review; 6 authoritative sources, 6 verified entries |
| 3 | /learn.html | None at page level | External review; founder judgement on overlap with the screening guides |
| 4 | /app-scam-decision-framework.html | None at page level | External review of the PSR reimbursement statements |
| 5 | /money-mule-financial-crime-networks-handbook.html | None at page level | External review of the corrected PSR and APP statements |
| 6 | /shadow-fleet-guide-part1.html | None at page level | External review; check consistency with A7A5 and Part 2 |
| 7 | /investment-scam-investigation-handbook.html | None at page level | External review; clear the unconfirmed flags recorded above |
| 8 | /aml-guide-part2.html | Remediation scope only (`cad926f`); record retention changed 31 December 2026 | Regulation 40 wording passed scoped external review at `bdf4e4b`; no whole page review |
