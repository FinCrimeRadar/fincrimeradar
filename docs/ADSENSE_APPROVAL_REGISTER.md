# AdSense catalogue approval register

Status: assessment, not an approval. Prepared by Claude Code on 29 December 2026 against `main` at `2c9afabd35285ea09b62cfe9eea1d37ba052198f`, plus the corrections in the pull request that carries this file. No human editorial approval is recorded here, no review date is recorded for any page, no page is made advertising eligible, and AdSense resubmission stays on HOLD. Every row below is a recommendation for the founder to accept, change or reject.

## What this assessment did and did not do

The brief asked for a full editorial read of all 73 indexable pages. That was not achieved to word-for-word depth, and this register does not claim it. What was done:

1. Every page: manifest and validator facts (page type, authoritative, secondary and internal source counts), ledger status counts, structure and heading digest, cross-page paragraph duplication scan (no article shares more than about 6 percent of its paragraph text with another page, so duplication is not a concern), time-sensitivity density, the page's own published disclosures of uncited claims, and a browser check of all 73 pages at 1280 and 390 pixels (146 checks: no JavaScript errors, no horizontal overflow, H1 visible on every page).
2. Selected pages, claim by claim against primary sources: the six sourcing repairs in this pull request, the corrections made in PR 68 and the pages named in the validator warning list. Prose quality was sampled on the Information Sharing guide, The Invisible Bank, the TM guide and the Sanctions guide; the sample read as practitioner writing, not templated text.
3. No page was read in full in this pass. A founder read of each page in tranche 1 is still required before approval and is the only thing that can turn a recommendation into an approval.

Hard gate used for every article: at least 3 authoritative sources by the validator's host classification, an `article` page type, a named author, no `changes_required` regulatory status, and no published disclosure that a material claim is uncited or unrechecked. The host classification is a heuristic (it does not count psr.org.uk, ico.org.uk or the Dutch judiciary, for example), which is why several pages that cite regulators sit below the gate. Whether to extend the host list is a founder decision and was not changed here.

## Summary

| Group | Count |
| --- | --- |
| Indexable pages in the sitemap | 73 |
| Articles | 63 |
| Articles recommended APPROVE (tranche 1: 10, tranche 2: 15) | 25 |
| Articles recommended REPAIR | 38 |
| Articles recommended NOINDEX | 0 |
| Utility, navigation and legal pages (permanently ad-ineligible) | 10 |
| Utility pages with a NOINDEX recommendation | 1 (supporters.html) |

## Recommended first advertising-eligible tranche (for explicit founder approval)

These 10 articles pass the gate, carry the cleanest disclosure record and are the least time-sensitive. Recommendation only: approving them means the founder reads each page, records a named approval and review date in `data/content_manifest.json`, and separately decides to enable advertising.

| Page | Words | Authoritative / secondary | Why it is in tranche 1 |
| --- | --- | --- | --- |
| /aml-guide-part1.html | 4607 | 17 / 0 | 17 authoritative sources and 40 verified ledger entries; the core UK legal framework reference. Time-sensitive reforms are labelled. |
| /customer-risk-score-decision-framework.html | 10637 | 8 / 0 | original governance framework, 8 authoritative sources, 35 verified ledger entries, no retained-as-estimate entries. An external review brief exists in docs/review-queue but no outcome is recorded there, so confirm before approval. |
| /e-commerce-fraud-system-guide.html | 5836 | 8 / 2 | original evidence-relay method with three worked decisions, 8 authoritative sources; an independent review record in docs/review-queue (outcome PASS on 18 October 2026, as that file states; it is not a founder approval and the page's manifest approval fields remain unset). |
| /failure-to-prevent-fraud-evidence-essay.html | 5763 | 8 / 0 | Evidence Essay on s199 ECCTA, 8 authoritative sources, 18 verified entries, competing interpretations set out. |
| /financial-crime-control-testing-framework.html | 9137 | 9 / 0 | original proof-chain method, 9 authoritative sources, 46 verified ledger entries. An external review brief exists in docs/review-queue; no outcome is recorded there. |
| /financial-crime-information-sharing-guide.html | 9494 | 11 / 3 | 11 authoritative sources, 30 verified entries, uncertainty stated openly. Two ICO pages it relies on are marked under review. |
| /gambling-white-label-blind-spot-guide.html | 4621 | 11 / 0 | 11 authoritative sources, UKGC investigations worked through, two judgement calls. |
| /money-mule-or-victim-case-file.html | 2016 | 6 / 3 | Case File format with staged evidence disclosure and five competing hypotheses; 6 authoritative sources. Format is still experimental per the Methodology page. |
| /scam-compound-money-laundering-guide.html | 7462 | 12 / 5 | 12 authoritative sources, nine-node typology with worked scenarios, 20 verified entries; long (7,462 words) but structured. |
| /the-invisible-bank-guide.html | 7279 | 8 / 0 | the only page with a recorded human approval and external review PASS (20 December 2026, PR 54); 8 authoritative sources. Also: no ledger entries; human approval and external review recorded 20 December 2026 (PR 54). |

Conditions before approval: (a) founder read and named approval per page; (b) confirm the external review outcome for the customer risk score and control testing frameworks, where briefs exist but no outcome is recorded; (c) the Money Mule or Victim Case File uses a format the Methodology page calls experimental; (d) every regulatory page needs the CLAUDE.md section 7 external review status confirmed, which this assessment cannot supply.

## Full register: articles

Columns: recommendation, tranche (1 = recommended first, 2 = approve later after the stated condition, - = repair first), counts of authoritative and secondary sources, verified and other ledger entries, and the reason. "Founder approval" is not recorded for any page.

| Page | Rec | Tier | Words | A / S | Ledger (verified / estimate / removed) | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| /aml-guide-part1.html | APPROVE | 1 | 4607 | 17 / 0 | 40 / 0 / 3 | Recommended for tranche 1: 17 authoritative sources and 40 verified ledger entries; the core UK legal framework reference. Time-sensitive reforms are labelled. |
| /customer-risk-score-decision-framework.html | APPROVE | 1 | 10637 | 8 / 0 | 35 / 0 / 0 | Recommended for tranche 1: original governance framework, 8 authoritative sources, 35 verified ledger entries, no retained-as-estimate entries. An external review brief exists in docs/review-queue but no outcome is recorded there, so confirm before approval. |
| /e-commerce-fraud-system-guide.html | APPROVE | 1 | 5836 | 8 / 2 | 14 / 0 / 0 | Recommended for tranche 1: original evidence-relay method with three worked decisions, 8 authoritative sources; an independent review record in docs/review-queue (outcome PASS on 18 October 2026, as that file states; it is not a founder approval and the page's manifest approval fields remain unset). |
| /failure-to-prevent-fraud-evidence-essay.html | APPROVE | 1 | 5763 | 8 / 0 | 18 / 0 / 0 | Recommended for tranche 1: Evidence Essay on s199 ECCTA, 8 authoritative sources, 18 verified entries, competing interpretations set out. |
| /financial-crime-control-testing-framework.html | APPROVE | 1 | 9137 | 9 / 0 | 46 / 0 / 0 | Recommended for tranche 1: original proof-chain method, 9 authoritative sources, 46 verified ledger entries. An external review brief exists in docs/review-queue; no outcome is recorded there. |
| /financial-crime-information-sharing-guide.html | APPROVE | 1 | 9494 | 11 / 3 | 30 / 0 / 0 | Recommended for tranche 1: 11 authoritative sources, 30 verified entries, uncertainty stated openly. Two ICO pages it relies on are marked under review. |
| /gambling-white-label-blind-spot-guide.html | APPROVE | 1 | 4621 | 11 / 0 | 11 / 0 / 0 | Recommended for tranche 1: 11 authoritative sources, UKGC investigations worked through, two judgement calls. |
| /money-mule-or-victim-case-file.html | APPROVE | 1 | 2016 | 6 / 3 | 12 / 0 / 0 | Recommended for tranche 1: Case File format with staged evidence disclosure and five competing hypotheses; 6 authoritative sources. Format is still experimental per the Methodology page. |
| /scam-compound-money-laundering-guide.html | APPROVE | 1 | 7462 | 12 / 5 | 20 / 0 / 0 | Recommended for tranche 1: 12 authoritative sources, nine-node typology with worked scenarios, 20 verified entries; long (7,462 words) but structured. |
| /the-invisible-bank-guide.html | APPROVE | 1 | 7279 | 8 / 0 | 0 / 0 / 0 | Recommended for tranche 1: the only page with a recorded human approval and external review PASS (20 December 2026, PR 54); 8 authoritative sources. Also: no ledger entries; human approval and external review recorded 20 December 2026 (PR 54). |
| /ai-agent-transaction-guide.html | APPROVE | 2 | 3239 | 5 / 4 | 10 / 1 / 0 | Tier 2. 5 authoritative sources. Liability analysis for AI agent payments is explicitly unsettled in the guide; needs external review of the regulatory framing. Also: 1 retained-as-estimate ledger entries. |
| /aml-guide-part2.html | APPROVE | 2 | 4494 | 10 / 0 | 9 / 2 / 0 | Tier 2. 10 authoritative sources; confirm the retained-as-estimate entries are labelled on the page. Also: 2 retained-as-estimate ledger entries. |
| /classification-asymmetry-guide.html | APPROVE | 2 | 4694 | 3 / 2 | 5 / 0 / 0 | Tier 2. Exactly 3 authoritative sources; the argument leans on one granted US patent and needs a second primary source for the fraud versus AML claims. |
| /crypto-travel-rule-sunrise-guide.html | APPROVE | 2 | 3210 | 7 / 2 | 8 / 1 / 1 | Tier 2. Time-sensitive (EU and UK Travel Rule sunrise) with 3 unconfirmed flags on the page; recheck before approval. Also: 1 retained-as-estimate ledger entries. |
| /digital-identity-cdd-intelligence-brief.html | APPROVE | 2 | 3215 | 9 / 0 | 13 / 0 / 0 | Tier 2. 9 authoritative sources, 13 verified entries, intelligence brief with dated status; strong candidate for tranche 2 after a recency check. |
| /fatf-recommendation-16-intelligence-brief.html | APPROVE | 2 | 4146 | 5 / 3 | 8 / 0 / 0 | Tier 2. Time-sensitive (highest density of dated and draft statements in the catalogue); 3 unconfirmed flags; confirm standard versus draft guidance status. |
| /investment-scam-investigation-handbook.html | APPROVE | 2 | 7673 | 6 / 4 | 9 / 0 / 0 | Tier 2. 6 authoritative sources; 3 unconfirmed flags to clear. |
| /learn.html | APPROVE | 2 | 3780 | 10 / 1 | 13 / 0 / 0 | Tier 2. Introductory page, 10 authoritative sources; overlaps with the screening guides, so confirm it adds practitioner value over them. |
| /mlro-handbook-part2.html | APPROVE | 2 | 2235 | 6 / 0 | 6 / 0 / 0 | Tier 2. 6 authoritative sources, no disclosure gaps; part 1 is the weaker half of the pair. |
| /perpetual-kyc-framework-guide.html | APPROVE | 2 | 3256 | 3 / 0 | 5 / 0 / 0 | Tier 2. Exactly 3 authoritative sources; built on the FCA 8 April 2026 review. |
| /private-markets-financial-crime-investigation-handbook.html | APPROVE | 2 | 4676 | 7 / 0 | 12 / 0 / 1 | Tier 2. 7 authoritative sources, 31 FAQ items (review for padding), composite case. |
| /shadow-fleet-guide-part1.html | APPROVE | 2 | 3992 | 9 / 7 | 17 / 0 / 0 | Tier 2. 9 authoritative sources, one unconfirmed flag; depends on the A7A5 and Part 2 caveats staying consistent. |
| /source-of-wealth-investigation-handbook.html | APPROVE | 2 | 2757 | 3 / 0 | 3 / 2 / 0 | Tier 2. Exactly 3 authoritative sources, retained-as-estimate entries and 3 unconfirmed flags; clear before approval. Also: 2 retained-as-estimate ledger entries. |
| /stablecoin-financial-crime-guide.html | APPROVE | 2 | 4820 | 3 / 1 | 16 / 0 / 0 | Tier 2. 3 authoritative sources; stablecoin facts are time-sensitive. |
| /stablecoin-series-guide-1.html | APPROVE | 2 | 12491 | 7 / 0 | 44 / 3 / 1 | Tier 2. 12,491 words, 7 authoritative sources, 48 ledger entries; consider splitting for usability; check against the 15 December 2026 Bank of England and FCA positions. Also: 3 retained-as-estimate ledger entries. |
| /a7a5-sanctions-evasion-guide.html | REPAIR | - | 4738 | 16 / 4 | 18 / 0 / 0 | Regulatory review status is changes_required. The A7A5 list-status claims rest on dated list checks that were repeated by one method, not independently re-downloaded. Also: regulatory review status changes_required. |
| /adverse-media-intelligence-guide.html | REPAIR | - | 2457 | 1 / 0 | 2 / 0 / 1 | 1 authoritative source. The AMLA dates were corrected in this review; the FATF Recommendation 12 statement remains unrechecked at the primary source. |
| /aml-guide-part3.html | REPAIR | - | 4178 | 6 / 0 | 13 / 2 / 2 | Page discloses uncited material claims: FCA enforcement totals, HM Treasury single supervisor statement, s166 FSMA and SMF17 scope. Also: 2 retained-as-estimate ledger entries. |
| /annex-1-firms-aml-blind-spot-guide.html | REPAIR | - | 2686 | 11 / 0 | 10 / 0 / 0 | Regulatory review status is changes_required, and the page has no visible author byline in the body (validator warning). Also: regulatory review status changes_required. |
| /app-scam-decision-framework.html | REPAIR | - | 3851 | 2 / 11 | 13 / 0 / 0 | 2 authoritative sources (needs 3) after the source-section fix, with 11 secondary. Framework is original and carefully caveated; add one more primary source or reclassify existing PSR references. |
| /certifications-dilemma.html | REPAIR | - | 4091 | 0 / 20 | 43 / 5 / 0 | Policy gate: 0 authoritative sources by host class because every figure comes from the issuing body. Prices and rules go stale, and the ABA CRCM terms could not be checked. Founder decision needed on whether issuer sites count as primary for their own offering; otherwise keep ad-ineligible. Also: 5 retained-as-estimate ledger entries. |
| /crypto-guide-part1.html | REPAIR | - | 2250 | 5 / 0 | 3 / 1 / 0 | Page discloses uncited material claims: FCA perimeter consultation and the FSMA authorisation timetable. Also: 1 retained-as-estimate ledger entries. |
| /crypto-guide-part2.html | REPAIR | - | 2402 | 4 / 0 | 5 / 0 / 0 | FSMA Cryptoassets Regulations 2026 points not re-read; SYSC now cited to FCA PS26/13 (PR 68 final). |
| /crypto-guide-part3.html | REPAIR | - | 2210 | 3 / 0 | 3 / 2 / 0 | Worked decision and sourcing were added in PR 68 and have not had external review; 3 authoritative sources, retained-as-estimate entries remain. Also: 2 retained-as-estimate ledger entries. |
| /crypto-guide-part4.html | REPAIR | - | 1789 | 4 / 0 | 5 / 0 / 0 | Page discloses uncited material claims: July and May 2026 OFAC wallet designations and how OFAC adds addresses. |
| /crypto-guide-part5.html | REPAIR | - | 2289 | 4 / 0 | 3 / 1 / 0 | POCA defence wording was qualified in PR 68 (defence where required, subject to statutory exemptions and exceptions). Needs the external statutory review under CLAUDE.md section 7 before approval. Also: 1 retained-as-estimate ledger entries. |
| /crypto-guide-part6.html | REPAIR | - | 1922 | 2 / 1 | 3 / 1 / 0 | 2 authoritative sources (needs 3). Technical wallet-screening reasoning is original; add one regulator source (OFAC or OFSI guidance). Also: 1 retained-as-estimate ledger entries. |
| /de-risking-judgement-call.html | REPAIR | - | 10394 | 14 / 1 | 38 / 6 / 0 | Hold for the external adversarial review. Six open legal points are published as unresolved and held as retained-as-estimate; no review outcome is recorded. Also: 6 retained-as-estimate ledger entries. |
| /deepfake-onboarding-guide.html | REPAIR | - | 2735 | 1 / 3 | 5 / 0 / 0 | 1 authoritative source by host class. The ABN AMRO facts were checked against the Rechtspraak press release and DutchNews in this review and match; the gap is a classifier limitation (Dutch judiciary host) plus the DSIT report host. Founder decision on host classification, or add a gov.uk source. |
| /false-positive-playbook.html | REPAIR | - | 2291 | 2 / 0 | 2 / 1 / 0 | 2 authoritative sources (needs 3). Scenario content is strong; add one primary source. Also: 1 retained-as-estimate ledger entries. |
| /fatf-guide-part1.html | REPAIR | - | 6750 | 6 / 0 | 8 / 0 / 1 | Page discloses that FATF Recommendation content and grey-listing statements were not rechecked at source (FATF site blocks non-interactive fetches). |
| /fatf-guide-part2.html | REPAIR | - | 3875 | 4 / 0 | 6 / 0 / 2 | Lists were rechecked against the 30 October 2026 FATF publications in this review. Narrative of the June plenary and the delisting process descriptions remain unrechecked. |
| /fraud-investigation-playbook.html | REPAIR | - | 4180 | 5 / 0 | 3 / 0 / 0 | Page discloses that the DAML stages and typologies are the guide's analysis or not rechecked. |
| /fraud-red-flags-guide.html | REPAIR | - | 2465 | 1 / 3 | 4 / 0 / 0 | 1 authoritative source by host class (PSR is a statutory regulator but its host is not on the validator list). PS24/7 date and APP statistics were corrected in PR 68. Founder decision on adding regulator hosts such as psr.org.uk, or add a legislation source. |
| /freezing-a-stablecoin-guide.html | REPAIR | - | 6668 | 6 / 4 | 10 / 1 / 0 | Regulatory review status is changes_required. Time-sensitive stablecoin terms and the Huione and USDH facts need a current recheck. Also: regulatory review status changes_required; 1 retained-as-estimate ledger entries. |
| /kyc-onboarding-dilemma.html | REPAIR | - | 5136 | 5 / 0 | 10 / 0 / 3 | Monzo fine, FATF 25 percent interpretive note and UKFIU terrorist financing defence material remain uncited. |
| /mlro-handbook-part1.html | REPAIR | - | 2867 | 4 / 0 | 22 / 2 / 0 | Page discloses that the FCA approval-process statements were not matched passage by passage. Also: 2 retained-as-estimate ledger entries. |
| /money-mule-financial-crime-networks-handbook.html | REPAIR | - | 3691 | 2 / 5 | 7 / 0 / 0 | 2 authoritative sources by host class (PSR host not on the list). Content corrected in PR 68; same founder host decision as the fraud red flags guide. |
| /pep-guide-part1.html | REPAIR | - | 3655 | 4 / 0 | 10 / 2 / 0 | FATF definitions and 1MDB DOJ figures uncited; FCA review and Obiang release were read directly in PR 68. Also: 2 retained-as-estimate ledger entries. |
| /pep-guide-part2.html | REPAIR | - | 2870 | 4 / 0 | 6 / 0 / 1 | Approval tiers are the guide's own practical guidance; tipping-off and earlier MLRO sign-off statements not rechecked. |
| /pep-guide-part3.html | REPAIR | - | 2659 | 4 / 0 | 7 / 0 / 0 | Danske and Raiffeisen scenarios rest on company press releases and are labelled illustrative; PEP database and MLRO approval points uncited. |
| /sanctions-compliance-guide.html | REPAIR | - | 2700 | 4 / 0 | 6 / 3 / 0 | OFAC 50 Percent Rule now cited (FAQ 399, this review). The OFAC blocking scope and the UK general prohibition test remain uncited. Also: 3 retained-as-estimate ledger entries. |
| /sar-guide-part1.html | REPAIR | - | 3609 | 12 / 0 | 11 / 0 / 0 | FCA defensive reporting guidance uncited (Handbook page not machine readable). |
| /sar-guide-part2.html | REPAIR | - | 2499 | 4 / 0 | 3 / 0 / 0 | Negative proposition on UK cash reporting thresholds stays uncited; low risk. |
| /sar-guide-part3.html | REPAIR | - | 2471 | 4 / 0 | 4 / 0 / 1 | Terrorism Act s21A attribution corrected this review. ECCTA s183 and NCA information powers still uncited. |
| /screening-alerts-guide.html | REPAIR | - | 4049 | 2 / 0 | 7 / 7 / 0 | 2 authoritative sources (needs 3). Worked numbers are labelled illustrative and are fine; add one primary source for the screening-obligation statements. Also: 7 retained-as-estimate ledger entries. |
| /screening-algorithm-tuning-guide.html | REPAIR | - | 4201 | 0 / 9 | 9 / 0 / 0 | 0 authoritative sources by host class (OpenSanctions documentation, GitHub and arXiv are primary for their own software but not regulators). Technical claims were spot checked in this review and one citation error was fixed; add the regulator source for any compliance assertion before approval. |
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
| /supporters.html | NOINDEX candidate (founder decision) | 210 | Supporters, utility, 210 words. Thin page with no editorial content; low value for a catalogue review. |
| /terms.html | APPROVE as indexable utility, never ad-eligible | 940 | Legal, 940 words. |

Outside the 73: 20 pages are not in the sitemap (17 archives, 2 tools, 1 incomplete) and are not assessed here. `scenario-lab.html` still has no H1, a known validator warning.

## Repairs made in this pull request

1. Validator: the sources section is now the best-evidenced qualifying heading, and headings that only start with the word Source ("Source", "Source of funds vs source of wealth", "Source Established") no longer count as the sources section. Six framework and guide pages had their real source lists hidden by an earlier callout heading (app scam framework, customer risk score, de-risking, control testing, information sharing, PEP part 2); their authoritative counts now read 2, 8, 14, 9, 11 and 4 respectively. Three regression tests were added and shown to fail on the old logic. The threshold is unchanged: the app scam framework still sits below it at 2.
2. Screening algorithm tuning guide: the arXiv 2603.11051 citation gave the wrong title and an author who is not on the paper; corrected to Smith, Sesodia, Lindenberg and Schroeder de Witt, "OpenSanctions Pairs: A Large-Scale Dataset for Pairwise Entity Matching". The Khalid Mehmood case and the 0.98 score were confirmed in Figure 1.
3. Adverse media guide: AMLA dates replaced with the AMLA page's own timeline (legal existence 26 June 2024, operations from 2025, direct supervision during 2028). The earlier wording ("assumed its powers 1 July 2025", direct supervision from January 2028) was not stated on the AMLA page.
4. SAR guide part 3: Terrorism Act 2000 s21A was wrongly attributed to the nominated officer alone; the section applies to a person in the regulated sector who fails to disclose to a constable or a nominated officer. Body, FAQ, disclosure and ledger corrected.
5. Sanctions compliance guide: the OFAC 50 Percent Rule statement is now cited to OFAC FAQ 399 (released 13 August 2014).
6. FATF guide part 2 and KYC onboarding dilemma: lists compared with the FATF publications of 30 October 2026 (same three call for action jurisdictions, same 22 under increased monitoring; Lebanon monitored, Libya on neither list). Two ledger entries were added.

Checked and found accurate, no change: the Deepfake onboarding guide ABN AMRO facts (47 accounts, 30 months with 6 suspended, more than EUR13,000 damages, against the Rechtspraak release of 17 June 2026) and the International Group of P&I Clubs figure of 12 member clubs.

## Items that need the founder or an external reviewer

- Decide whether to extend the validator's authoritative host list (psr.org.uk, ico.org.uk, ofcom.org.uk, the Dutch judiciary) or to leave those pages below the gate until they add a legislation or gov.uk source. This changes eligibility rules, so it was not done here.
- Certifications dilemma and Screening algorithm tuning guide cite the issuing body or the software project itself; decide whether that counts as primary for those claims.
- External adversarial review (CLAUDE.md section 7) is not recorded for any page except The Invisible Bank. Priority pages: systemic stablecoins, crypto parts 3 and 5, de-risking, customer risk score, control testing.
- Two ledger quality items remain from the backlog: about 35 non-stablecoin claim texts still carry drafting language, and the Taylor Wessing commentary stays retained-as-estimate.
- 62 pages have no recorded review date. None was invented.
