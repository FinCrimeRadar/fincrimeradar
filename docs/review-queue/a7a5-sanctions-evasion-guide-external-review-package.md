# External review package: A7A5

Page: `/a7a5-sanctions-evasion-guide.html` (changes_required). Prepared 30 December 2026 against the working branch after `main` `b658310` (head at preparation `b658310`).

Status: **PREPARED, NOT REVIEWED. No independent page-level review outcome is recorded here.** Only the founder records a reviewer name, date and verdict, and only from a review that was actually run outside the Claude Code session (ChatGPT or Codex, per CLAUDE.md section 7). Claude Code launched no review. Existing claim-level ledger notes are not page-level reviews and are not counted.

Ledger entries for this page: 18. Statuses: {'verified': 18}.

Claims that require this external review (CLAUDE.md section 7): which regulation applies to which entity or activity, statutory applicability, what an authority legally established, and any definition that determines a scenario outcome, as listed in section 2 and in the page text.

## 0. Known concerns for the reviewer

Register concern: the A7A5 list-status claims rest on dated list checks repeated by one method, not independently re-downloaded. Reviewer to re-check each designation and list status against the live OFAC, UK Sanctions List and EU sources at the review date, and whether the page distinguishes a designation of the token, its issuer and related exchanges.

## 1. Reviewer prompt (paste-ready)

You are an independent regulatory and factual reviewer, separate from the author. Review the page text and ledger claims below. For every ledger claim, check the wording against the cited primary source and report PASS, PASS WITH REFINEMENT or FAIL, quoting the source wording where you disagree. Then check, with the page text: (1) regulatory applicability, scope, conditions and legal effect are stated precisely; (2) every scenario, quiz answer and feedback string separates what the source establishes, how the page applies it, and what it recommends; (3) no inference or recommendation is presented as the wording or mandatory conclusion of an authority; (4) enforcement actions are described as allegations, investigations or findings exactly as the source describes them; (5) statements about FinCrimeRadar's own sourcing or verification are accurate; (6) dated figures and designations are still current at the review date. Finish with an overall verdict, PASS or HOLD, and a numbered list of bounded corrections. Do not suggest changes beyond accuracy.

## 2. Ledger claims as recorded

| Ledger ID | Status | Claim text as recorded | Primary source | Verified on |
| --- | --- | --- | --- | --- |
| `a7a5-sanctions-evasion-guide.trm-72bn-a7a5-token-volume.001` | verified | TRM Labs, 2026 Crypto Crime Report, published 28 January 2026, covering CY2025: the A7A5 token itself "processed more than USD 72 billion in total volume." This is the token-level figure, distinct from the broader A7 wallet-cluster figure and the leak-derived figure logged separately below; do not sum with either. | TRM Labs, 2026 Crypto Crime Report https://www.trmlabs.com/reports-and-whitepapers/2026-crypto-crime-report | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.trm-39bn-a7-wallet-cluster.001` | verified | TRM Labs, 2026 Crypto Crime Report, same publication and date as the $72bn A7A5 token figure: the broader A7 wallet cluster, distinct from the A7A5 token specifically, is "linked to at least USD 39 billion" via TRM's standard on-chain wallet-clustering methodology. Corrects a $38bn figure carried in secondary reporting; the primary text says 39. | TRM Labs, 2026 Crypto Crime Report https://www.trmlabs.com/reports-and-whitepapers/2026-crypto-crime-report | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.trm-83bn-leak-attributed-volume.001` | verified | TRM Labs, "Stablecoins at Scale: Broad Adoption and Highly Concentrated Illicit Networks" blog, published 17 February 2026, three weeks after the 2026 Crypto Crime Report: "a leak of internal A7 communications enabled attribution of a large group of addresses associated with at least USD 83 billion in direct volume." Different methodology from the $39bn wallet-cluster figure, leak-derived attribution, not standard clustering. TRM does not state whether this address set subsumes, overlaps with, or is wholly separate from the $39bn wallet cluster; this relationship is genuinely unresolved in the source and must be presented as such, not assumed either way. | TRM Labs, Stablecoins at Scale: Broad Adoption and Highly Concentrated Illicit Networks https://www.trmlabs.com/resources/blog/stablecoins-at-scale-broad-adoption-and-highly-concentrated-illicit-networks | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.chainalysis-93.3bn-processed.001` | verified | Chainalysis, 2026 Crypto Crime Report, published 5 March 2026 (confirmed via the page's own metadata, article:published_time 2026-03-05, and byline "March 5, 2026 / Chainalysis Team"): the A7A5 token "processed $93.3 billion in transactions," covering "less than a year" / "in just 10 months" from A7A5's February 2025 launch, a roughly 10-month window, not full CY2025 like the TRM figures. Different provider and different measurement window from the $72bn TRM token figure; not directly comparable for that reason, a correctly-different figure, not a conflict requiring resolution. Caution: a secondary summary of this report (fibo-crypto.fr) misattributes TRM's $72bn figure as "$72 billion of the total sanctions evasion volume" within its Chainalysis summary; do not cite that blended figure from that source under any circumstances. | Chainalysis, 2026 Crypto Crime Report https://www.chainalysis.com/blog/crypto-sanctions-2026/ | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.trm-osc-a7-leaks-scope-discrepancy.001` | verified | TRM Labs and the Open Source Centre (OSC), "The A7 Leaks: TRM's On-Chain Analysis of Russia's Cryptocurrency Connections," published 12 June 2026, a joint investigation (provenance TRM+OSC together, not TRM alone, distinct from the TRM-only attribution on the three TRM figures above), based on leaked internal A7 documents plus on-chain analysis. The article's own text is internally inconsistent about scope, a genuine source-quality discrepancy, not a table row: intro states "A7's on-chain volume of over USD 166 billion," framed as the broader A7 network; body, same article, states "The reported on-chain volume of USD over 166B billion in A7A5 transactions is inflated, roughly USD 35B appears to stem from circular transfers between A7 and other Russian sanction evasion-related actors," the same $166bn figure now framed as A7A5-specific, contradicting the intro; FAQ #2, same article, states "roughly one-third of A7A5's reported on-chain volume of USD 110 billion stems from circular transfers," a third figure ($110bn) for A7A5's on-chain volume, with "roughly one-third" (~$37bn) not quite matching the body's "roughly $35bn" for the same circular-transfer claim. Do not treat $166bn as directly comparable to the $72bn/$83bn/$93.3bn figures; do not assume $166bn represents only A7A5 versus broader A7 network activity, or vice versa; do not subtract $35bn (or one-third of $110bn) from either $166bn or $110bn to manufacture a corrected net figure, TRM does not disclose enough methodology to justify that arithmetic as authoritative; do not treat $110bn as a replacement for $166bn, or either as superseding the other reconciled figures. | TRM Labs and the Open Source Centre, The A7 Leaks: TRM's On-Chain Analysis of Russia's Cryptocurrency Connections https://www.trmlabs.com/resources/blog/the-a7-leaks-trms-on-chain-analysis-of-russias-cryptocurrency-connections | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.uk-fcdo-9.3bn-figure.001` | verified | UK Government (FCDO, Stephen Doughty MP), press release, 20 August 2025: A7A5 "has moved $9.3bn on a dedicated crypto exchange in just four months," a fifth, distinct volume figure, from a government source rather than a blockchain analytics provider, and a different measurement window (roughly February-June 2025) than any of the four TRM/Chainalysis figures or the June 2026 TRM+OSC discrepancy. Flag its existence and government (not analytics-provider) attribution; do not attempt to reconcile it against the other figures or fold it into the four-row methodology table. | UK targets sanctions circumvention and crypto networks exploited by Russia https://www.gov.uk/government/news/uk-targets-sanctions-circumvention-and-crypto-networks-exploited-by-russia | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.ofac-treasury-14aug2025-entities.001` | verified | US Treasury (OFAC) press release, 14 August 2025, entity-by-entity, legal basis distinguished per entity: Garantex, re-designated, originally designated 5 April 2022 under E.O. 14024 (Russian financial services sector), additionally designated in this action under E.O. 13694 as amended (cyber authorities) for material assistance to cyber-enabled activities, officially designated, dual legal basis. Grinex, designated under E.O. 13694 as amended for being owned/controlled by or acting for/on behalf of Garantex, a derivative/ownership finding, officially designated. A7 LLC, designated under E.O. 13694 as amended for material assistance to Garantex, a direct finding, officially designated. A71 LLC and A7 Agent LLC (A7 subsidiaries), designated under E.O. 13694 as amended for being owned/controlled by A7, derivative, officially designated. Old Vector (the A7A5 issuer), designated under E.O. 13694 as amended for material assistance to A7, a direct finding, officially designated. Sergey Mendeleev, Aleksandr Mira Serda, and Pavel Karavatsky (Garantex individuals), designated under E.O. 13694 as amended for being owned or controlled by, or having acted or purported to act for or on behalf of, directly or indirectly, Garantex (the press release states these as alternative grounds and does not say which applies to each individual; Treasury describes Mendeleev as co-founder, Mira Serda as co-owner and chief commercial officer, and Karavatsky as co-owner and regional director), derivative, officially designated. InDeFi Bank and Exved, designated under E.O. 13694 as amended for being owned/controlled by Mendeleev specifically, not Garantex directly, a second-order derivative finding, officially designated. Ilan Shor and Promsvyazbank (PSB) are referenced in this press release as already-sanctioned beneficial owners of A7/A71/A7 Agent, but were NOT newly designated in this specific action; their own designation basis and dates are pre-existing and were not independently verified in this ledger entry, verify separately before citing a basis for either. Meer / CJSC Tengricoin is NOT mentioned anywhere in this press release. The A7A5 token itself is not named as a blocked "person" anywhere in this release; sanctions law designates persons, not token contracts, and this release does not depart from that model. UPGRADED 2026-08-30: the "Meer / CJSC Tengricoin not OFAC-designated" finding, originally resting only on this press release's silence, was independently strengthened by downloading the complete, current OFAC SDN CSV export directly (treasury.gov/ofac/downloads/sdn.csv, 19,321 entries) and full-text searching it; neither "Meer" nor "Tengricoin" appears anywhere in the file. The same file was cross-validated as genuine and current by confirming it correctly lists Garantex Europe OU, A7 LLC, A71 LLC, A7 Agent LLC, Grinex, Old Vector LLC, and the Mendeleev/Mira Serda/Karavatsky individual entries exactly as this press release describes them, including the "Linked To" cross-references matching this release's own stated relationships. Absence from a genuinely current, complete list export is materially stronger evidence than absence from one press release's silence, and this entry's OFAC-negative-status claim for Meer/Tengricoin should now be cited on that basis. | Treasury Sanctions Network Providing Revenue for Russia's War Machine; cross-checked against the current OFAC SDN list export https://home.treasury.gov/news/press-releases/sb0225; https://www.treasury.gov/ofac/downloads/sdn.csv | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.ofsi-uk-20aug2025-entities.001` | verified | UK Government (OFSI/FCDO, Stephen Doughty MP) press release, 20 August 2025, corroborated by law firm secondary summaries citing the same primary notice (Notice_Russia_200825.pdf, not independently fetched, flag as the next-level primary source if granular designation reasoning is needed): Grinex LLC and Old Vector LLC, designated under the Russia sanctions regime, officially designated. CJSC Tengricoin, designated; this is the entity that operates the Meer.kg exchange per secondary reporting. The primary press release names "Meer" directly as a target in its own text ("Sanctions also hit the Grinex and Meer cryptocurrency exchanges"), while the more granular entity list names the operating company, CJSC Tengricoin. Meer is therefore UK-designated (via its operating entity), in direct contrast to its OFAC status (not designated per claimId a7a5-sanctions-evasion-guide.ofac-treasury-14aug2025-entities.001), a genuine, load-bearing cross-jurisdictional divergence, not a discrepancy to resolve away. UPDATE 2026-08-30: Meer/CJSC Tengricoin has since also been EU-designated, 23 April 2026, roughly eight months after this UK action (see claimId a7a5-sanctions-evasion-guide.meer-eu-designation-23apr2026.001); this is a live, evolving sanctions picture across jurisdictions, not a single static snapshot, and should be presented as such. OJSC Capital Bank of Central Asia and Altair Holding SA, also designated in the same action, Kyrgyz/Central Asian financial infrastructure. Individuals Leonid Shumakov, Zhanyshbek Uulu Nazarbek, and Kantemir Kaparbekovich Chalbayev (the last identified elsewhere as director of Capital Bank of Central Asia), designated in the same action, officially designated. The UK press release separately states A7A5 "has moved $9.3bn on a dedicated crypto exchange in just four months" (logged separately as claimId a7a5-sanctions-evasion-guide.uk-fcdo-9.3bn-figure.001). | UK targets sanctions circumvention and crypto networks exploited by Russia https://www.gov.uk/government/news/uk-targets-sanctions-circumvention-and-crypto-networks-exploited-by-russia | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.eu-article5ba-token-ban.001` | verified | CORRECTED 2026-08-30 on the instrument-vs-person point, prior wording below is superseded, not merely restated: independently corroborated by the user via two additional sources beyond this guide's own research (a Mayer Brown 19th-sanctions-package client alert and an EU-sanctions-focused legal blog), both describing Article 5ba's actual mechanism as a transaction ban on crypto-assets listed on Annex LIII, currently only A7A5, a structurally separate list and legal concept from the person-designation list under Regulation 269/2014. The EU does not call the token a "designated person"; it lists it on Annex LIII under a distinct prohibition. The EU is the only jurisdiction of the three with an instrument-level transaction ban reaching the token itself, but that is legally distinct from all three jurisdictions' person-designation tracks, including the EU's own. PRIOR WORDING (retained for audit trail, do not cite): described the EU mechanism only as "a direct, standalone prohibition," without the Annex LIII list distinction, which risked reading as a person-designation-equivalent for the token. Structurally distinct mechanism, verified against Council of the European Union and European Commission press releases (consilium.europa.eu, 23 October 2025) plus multiple law firm citations of the actual regulation numbers (Herbert Smith Freehills, Lexology, Noerr); the underlying EUR-Lex text of Council Regulation (EU) 2025/2033 (the Article 5ba amendment itself, distinct from the person-designation Implementing Regulation 2025/2035 verified separately below) was not independently fetched this session, flag as the next-level primary source before citing specific Annex LIII or Article 5ba text verbatim. Article 5ba of Council Regulation (EU) No 833/2014, inserted by Council Regulation (EU) 2025/2033, prohibits engaging, directly or indirectly, in any transaction involving a crypto-asset listed on Annex LIII, adopted 23 October 2025, published in the Official Journal 3 November 2025, effective 25 November 2025 (not the adoption date). No equivalent instrument-level ban exists in either the US or UK regimes verified for this guide. | Council Regulation (EU) 2025/2033 amending Regulation (EU) No 833/2014 (Article 5ba, Annex LIII) https://www.consilium.europa.eu/en/press/press-releases/2025/10/23/ | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.eu-reg269-person-designations.001` | verified | CORRECTED 2026-08-30, upgraded from functional description to direct primary-text confirmation: EUR-Lex text of Council Implementing Regulation (EU) 2025/2035 (CELEX:32025R2035), fetched and searched directly this session, confirms three entities individually named and designated under Regulation (EU) No 269/2014, dated 23 October 2025, not the functionally-described "developer"/"platform operator" language used in prior wording. Entity 645, "Limited Liability Company Old Vector" (Russian: "Олд Вектор"), Kyrgyzstan-registered 13 December 2024: "LLC Old Vector is the issuer of A7A5, a stablecoin which is backed by fiat rouble deposits in the bank accounts of PSB Bank... For every rouble spent on A7A5, an equivalent sum is deposited into PSB Bank, thereby increasing the State-owned institution's capital." Received partial financing from VEB.RF. Entity 650, "Grinex" (Russian: "Гринекс"), Kyrgyzstan-registered 27 December 2024: "Grinex is a crypto-currency exchange" serving as a major trading platform for the A7A5 stablecoin, "supporting and benefitting from the Government of the Russian Federation." This confirms Grinex by name directly in the regulation's own annex text, resolving the prior "name not confirmed" hedge. Entity 683, "Limited Liability Company A7" (Russian: "Общество С Ограниченной Ответственностью 'А7'"), Russia-registered 2 September 2024: "LLC A7 is a Russian company which is partially owned by PSB Bank" and co-created the A7A5 stablecoin, received loans from VEB.RF; this is a fourth, separately confirmed EU designation not previously logged as confirmed by name. Direct full-text search of this same document for "A71" and "A7 Agent" found no matches; those two entities do not appear to be part of this specific 23 October 2025 listing, consistent with reporting that their EU designation, if any, came later (see claimId a7a5-sanctions-evasion-guide.a71-a7agent-later-designations.001). The document's own text does not use "developer" as a formal listing descriptor anywhere; that term should not be used to describe any of these three entities' designation basis going forward. PRIOR WORDING (retained for audit trail, do not cite): described these as "the 'developer,' the Kyrgyz issuer (Old Vector), and the operator of the platform," functionally rather than by confirmed name, and did not include A7 LLC as a fourth EU-designated entity. Also relevant to the same package's broader Article 5ad framework: eight additional financial institutions/entities (Tajikistan, Kyrgyzstan, UAE, Hong Kong) were made subject to transaction bans for facilitating circumvention, background context, not core to the A7A5-specific entity list. | Council Implementing Regulation (EU) 2025/2035 of 23 October 2025 implementing Regulation (EU) No 269/2014 (CELEX:32025R2035) https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025R2035 | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.shadow-fleet-differentiation.001` | verified | FinCrimeRadar's own existing published guides, shadow-fleet-guide-part1.html ("Vessel Sanctions Fundamentals: What the Shadow Fleet Actually Is") and shadow-fleet-guide-part2.html ("The Shadow Fleet Investigation Playbook"), cover a distinct sanctions-evasion network: vessel-based physical infrastructure (oil tankers, flag-of-convenience registration, ship-to-ship transfers, AIS spoofing, fraudulent P&I insurance), not the crypto/stablecoin settlement infrastructure this guide covers. Used to source this guide's required differentiation note: both are examples of purpose-built sanctions-evasion infrastructure in the general sense, but the two networks, actors, and evasion mechanisms are unrelated, and a reader should not conflate a vessel-based "shadow fleet" with the A7A5 stablecoin network. | FinCrimeRadar, Shadow Fleet guides, Parts 1 and 2 (site's own existing published content) https://fincrimeradar.org/shadow-fleet-guide-part1.html; https://fincrimeradar.org/shadow-fleet-guide-part2.html | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.token-topology-crossref-guide3.001` | verified | Cross-referenced from the shared TOKEN_TOPOLOGY_AND_CROSS_CHAIN_CONTROLS dependency already closed against stablecoin-financial-crime-guide.html (claimId stablecoin-series-guide-3.token-topology-fatf-recommendation-vulnerability.001), not independently re-verified this session: FATF's para 56 finding that "interoperability across multiple blockchains may weaken a key control available to stablecoin issuers, namely the ability to freeze or blacklist assets, where centrally issued stablecoins circulate on other blockchains in the form of newly created (wrapped) stablecoins of the original stablecoins." Applied here to note that whether the EU's Article 5ba transaction ban, or any OFAC/OFSI-driven freeze request, actually reaches a bridged or wrapped representation of A7A5 is an open token-topology question this guide's sanctions research does not itself resolve. | FATF, Targeted Report on Stablecoins and Unhosted Wallets - Peer-to-Peer Transactions, March 2026, para 56 (cross-referenced, see stablecoin-series-guide-3.token-topology-fatf-recommendation-vulnerability.001) https://www.fatf-gafi.org/content/dam/fatf-gafi/publications/targeted-report-on-stablecoins-and-unhosted-wallets.pdf.coredownload.inline.pdf | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.meer-eu-designation-23apr2026.001` | verified | CJSC TengriCoin, described in the Official Journal text as operating the Meer platform, was designated by the EU on 23 April 2026 (Council Implementing Regulation (EU) 2026/509, entry 725), by the UK on 20 August 2025 (ref. RUS2984), and does not appear on the OFAC SDN list as downloaded on 6 December 2026, nor was it found in the sdn.csv and alt.csv exports retrieved on 28 December 2026 (search terms: tengricoin, tengri, tengritoken, meer; no entity match). That is a result for those terms in that export on that date, not conclusive absence of any OFAC measure. | Council Implementing Regulation (EU) 2026/509 of 23 April 2026 https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32026R0509 | 2026-12-29 |
| `a7a5-sanctions-evasion-guide.a71-a7agent-later-designations.001` | verified | A71 Limited Liability Company and A7 Agent Limited Liability Company, UK designation CONFIRMED directly against the primary source: the GOV.UK publication "List of Russia sanctions designations, 16 June 2026" lists both '"A71" LIMITED LIABILITY COMPANY' and '"A7 AGENT" LIMITED LIABILITY COMPANY' as designated on 16 June 2026, under the heading covering entities involved in supporting Russia's invasion of Ukraine and connecting the Russian financial sector to global markets, including circumvention of Western financial sanctions. This date is later than, and distinct from, these two entities' original 14 August 2025 OFAC designation (claimId a7a5-sanctions-evasion-guide.ofac-treasury-14aug2025-entities.001); the UK action came roughly ten months after the US one. EU designation, 23 July 2026, is corroborated by a specialised sanctions-data aggregator (OpenSanctions) citing this exact date and the EU's Directorate-General for Financial Stability as the designating authority, consistent with the EU's 21st sanctions package (Regulation (EU) 2026/1844 and Council Implementing Regulation (EU) 2026/1843, both 23 July 2026) reported by multiple law firms (Bird & Bird, Skadden, Covington, Steptoe, White & Case, Baker McKenzie). EU designation CONFIRMED against the primary EUR-Lex Official Journal text of Council Implementing Regulation (EU) 2026/1843 of 23 July 2026 (read 28 December 2026): entry 953 'Limited Liability Company A71' and entry 952 'A7 Agent Limited Liability Company', both listed 23.7.2026. | List of Russia sanctions designations, 16 June 2026 https://www.gov.uk/government/publications/list-of-russia-sanctions-designations-16-june-2026 | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.mendeleev-uk-designation-26may2026.001` | verified | Sergey Mendeleev, UK designation CONFIRMED directly against the primary source: the GOV.UK publication "List of Russia sanctions designations, 26 May 2026" lists 'Sergey MENDELEEV' as designated on 26 May 2026, under the heading covering entities and individuals involved in supporting the Russian financial sector. This is a later, distinct UK designation from Mendeleev's original 14 August 2025 OFAC designation (claimId a7a5-sanctions-evasion-guide.ofac-treasury-14aug2025-entities.001). The same primary page and a separate targeted search found no mention of Aleksandr Mira Serda or Pavel Karavatsky anywhere in UK sanctions-designation search results checked this session; their UK status genuinely diverges from Mendeleev's in what was checked, this must not be assumed to match his, and should be recorded as "not confirmed in sources checked" rather than either "designated" or "not designated." | List of Russia sanctions designations, 26 May 2026 https://www.gov.uk/government/publications/list-of-russia-sanctions-designations-26-may-2026 | 2026-08-30 |
| `a7a5-sanctions-evasion-guide.garantex-uk-eu-dates-unconfirmed.001` | verified | Garantex was designated by the UK on 4 May 2022 (UK Sanctions List ref. RUS1421, entry last updated 9 April 2025) and by the EU on 24 February 2025 (Council Implementing Regulation (EU) 2025/389, entry 541). | UK Sanctions List (CSV export, report date 2 December 2026) https://sanctionslist.fcdo.gov.uk/docs/UK-Sanctions-List.csv | 2026-12-06 |
| `a7a5-sanctions-evasion-guide.a7-llc-uk-status-unconfirmed.001` | verified | A7 LIMITED LIABILITY COMPANY is on the UK Sanctions List under ref. RUS2718, designated 20 May 2025 under the Russia (Sanctions) (EU Exit) Regulations 2019. Its EU designation under Regulation 269/2014 is 23 October 2025 (claimId a7a5-sanctions-evasion-guide.eu-reg269-person-designations.001). A7 OOO (A7 LLC) is also listed under the separate Moldova-related EU regime in Council Implementing Regulation (EU) 2025/1434 of 15 July 2025 (legal persons, listing dated 15 July 2025; EUR-Lex Official Journal text read 28 December 2026); this guide does not analyse that regime. | UK Sanctions List (CSV export, report date 2 December 2026) https://sanctionslist.fcdo.gov.uk/docs/UK-Sanctions-List.csv | 2026-12-29 |
| `a7a5-sanctions-evasion-guide.status-recheck-6dec2026.001` | verified | As checked on 6 December 2026: Old Vector LLC (UK ref. RUS2985), Grinex (RUS2983) and CJSC TengriCoin (RUS2984) were designated by the UK on 20 August 2025; A71 LLC (RUS3648) and A7 Agent LLC (RUS3659) on 16 June 2026. A71 LLC (entry 953) and A7 Agent LLC (entry 952) were designated by the EU on 23 July 2026 (Council Implementing Regulation (EU) 2026/1843). Aleksandr Mira Serda and Pavel Karavatsky, who are on the OFAC SDN list, do not appear on the UK Sanctions List (report date 2 December 2026) or in the EU consolidated list (file generated 27 November 2026). Sergey Mendeleev is on the UK list (26 May 2026) and does not appear in the EU consolidated list. The A7A5 token is listed in Annex LIII to Regulation 833/2014 (Article 5ba, Regulation (EU) 2025/2033, entry into force 25 November 2025). Refreshed 28 December 2026: the same UK designations (RUS2983, RUS2984, RUS2985, RUS3648, RUS3659, RUS3614 Mendeleev, RUS2718 A7 LLC) were found in the UK Sanctions List CSV with report date 23 December 2026; Mira Serda and Karavatsky were not found in that CSV under the spellings and fragments searched (serda, karavat, khoseluis, joseluis); the consolidated Regulation 269/2014 text of 16 November 2026 carries entry 952 (A7 Agent, 23.7.2026), entry 725 (TengriCoin, 23.4.2026) and entry 683 (A7 LLC, 23.10.2025), and no entry was found for Mira Serda, Karavatsky or Sergey Mendeleev. The OFAC SDN export (28 December 2026) carries Old Vector, Grinex, A7, A71, A7 Agent, Mira Serda, Karavatsky and Sergey Mendeleev (programme CYBER4). Not found means not found in that export on that date for those terms, not conclusive absence of designation. | UK Sanctions List (CSV export, report date 2 December 2026) https://sanctionslist.fcdo.gov.uk/docs/UK-Sanctions-List.csv | 2026-12-29 |

## 3. Full page text as published

Skip to content
This guide's content works without JavaScript. The site footer at the bottom of the page requires JavaScript to load.

 Knowledge Hub
 Scenario Lab
 About
 KYB Lab
 Start here →

 🔗 Stablecoin Series · Sanctions Evasion Infrastructure

 A7A5:
How a Stablecoin Became Sanctions Evasion Infrastructure

 Three regulators, three legal mechanisms, and one token that isn't itself "designated" as a person under any of them, though one jurisdiction restricts it directly through an entirely different legal tool. The precision here isn't pedantry, it's the difference between a screening system that works and one that doesn't.

 Written by Pratik Zanke

 ⏱ 24 min read
 🔎 Interactive
 🎓 Practitioner Level
 📋 2 Scenarios

 Part of FinCrimeRadar's Stablecoin Series, which also covers why stablecoins became a compliance priority, the FCA authorisation perimeter for non-systemic issuers, the joint Bank of England/FCA regime for systemic stablecoins, unhosted wallets and P2P transfer visibility gaps, and what actually happens when a stablecoin gets frozen. All six guides in the series are now published and are linked in the series navigation above.

 Primer

 What A7A5 actually is

 A7A5 is a rouble-referenced stablecoin, issued by a Kyrgyzstan-registered company called Old Vector, that launched in February 2025 and, within months, was processing tens of billions of dollars in volume across a network built around Garantex, a previously-sanctioned Russian exchange, and its successor Grinex. Every major blockchain analytics provider that has looked at it, TRM Labs, Chainalysis, and a joint TRM/Open Source Centre investigation, treats it as connected to sanctions evasion at scale.

 What makes this case worth a dedicated guide isn't the existence of a sanctioned stablecoin, that's a familiar story. It's the shape of the infrastructure. A7A5 doesn't read as a legitimate token that criminals later exploited; it reads as purpose-built settlement infrastructure, issued from a jurisdiction with looser sanctions exposure, routed through an exchange network with continuity from an already-sanctioned predecessor, at a scale consistent with institutional rather than retail use. That's the thesis this guide holds to throughout: a state-aligned financial ecosystem appears capable of creating its own settlement infrastructure when conventional financial rails are restricted, not simply "criminals used crypto." The distinction matters because it changes what a practitioner should actually be looking for, continuity of control and personnel across supposedly separate entities, not just a transaction that happens to touch a flagged address.

 Three regulators have acted on this network, the US Treasury's Office of Foreign Assets Control (OFAC), the UK's Office of Financial Sanctions Implementation (OFSI), and the Council of the European Union, each on its own timeline, under its own legal mechanism, reaching different entities. OFSI implements the sanctions; the current designations themselves sit on the UK Sanctions List, not the older OFSI Consolidated List, which closed 28 January 2026. None of the three designates the A7A5 token itself as a sanctioned "person," including the EU. The EU is the only one of the three that restricts the token directly, but it does so through a wholly separate legal tool, a transaction-ban listing, not a person-designation. Getting that distinction right is most of what this guide is for.

 How to use this guide
 Work through the methodology section before citing any A7A5 volume figure in a report, there are four legitimate, non-additive numbers in circulation and picking the wrong one, or summing them, will misstate the case. Then work the sanctions-status section entity by entity; do not skip to a single yes/no answer.

 Before You Continue

 This is not the Shadow Fleet

 FinCrimeRadar's existing Shadow Fleet guides cover a genuinely different sanctions-evasion network: vessel-based physical infrastructure, oil tankers, flag-of-convenience registration, ship-to-ship transfers, AIS spoofing, and fraudulent insurance arrangements used to move sanctioned Russian oil. A7A5 is crypto-native settlement infrastructure, a stablecoin and its exchange network. Both are examples of purpose-built sanctions-evasion infrastructure in the general sense, and both involve Russia-linked sanctions circumvention, but the actors, mechanisms, and evidence bases are entirely unrelated. Do not conflate the two when researching either.

 Methodology

 Four numbers, none of them wrong, none of them additive

 Every serious piece of analysis on A7A5 cites a volume figure. Four different, legitimate figures exist, from two providers (TRM Labs, Chainalysis), covering different objects, different windows, and different methodologies. None of them is "the" number. Presenting one as definitive, or adding them together, misstates what's actually known.

 Provider & datePeriodObject measuredMetric (verbatim)Value

 TRM Labs, 28 Jan 2026CY2025A7A5 token itself"processed more than USD 72 billion in total volume"$72bn

 TRM Labs, 28 Jan 2026CY2025Broader A7 wallet cluster (standard clustering)"linked to at least USD 39 billion"$39bn

 TRM Labs, 17 Feb 2026CY2025 (leak-derived)Leak-attributed address group"associated with at least USD 83 billion in direct volume"$83bn

 Chainalysis, 5 Mar 2026~10 months (Feb 2025 launch)A7A5 token itself"processed $93.3 billion in transactions"$93.3bn

 These are non-additive for three separate reasons, not one. The $72bn and $39bn figures measure different objects (the token specifically versus the broader wallet cluster) using the same CY2025 window. The $83bn figure uses a different methodology entirely, leak-derived attribution rather than standard on-chain clustering, and TRM does not state whether that address set overlaps with, sits inside, or is wholly separate from the $39bn cluster; treat that relationship as genuinely unresolved, not as containment or addition. The $93.3bn Chainalysis figure covers a shorter, differently-dated window from a different provider, so it isn't directly comparable to the $72bn TRM figure even though both measure the token itself. Caution: a secondary summary of the Chainalysis report misattributes TRM's $72bn figure as part of "the total sanctions evasion volume" inside its own Chainalysis write-up; that blended figure should never be cited.

 Separate discrepancy, not a fifth row: the June 2026 "A7 Leaks" report

 TRM Labs and the Open Source Centre jointly published "The A7 Leaks" on 12 June 2026, based on leaked internal A7 documents. The article is internally inconsistent about what it's actually measuring: its introduction cites "A7's on-chain volume of over USD 166 billion" as a broader-network figure, its body reframes the same $166bn as A7A5-specific while noting "roughly USD 35B appears to stem from circular transfers," and its FAQ cites a third figure, "USD 110 billion," for what it calls A7A5's on-chain volume, with "roughly one-third" of that figure (~$37bn) not quite matching the body's ~$35bn circular-transfer estimate.

 Do not treat $166bn as comparable to the four-row table above. Do not assume it represents A7A5 specifically rather than the broader A7 network, or vice versa, the source itself supports neither reading consistently. Do not subtract the circular-transfer estimate from either $166bn or $110bn to manufacture a corrected net figure; TRM does not disclose enough methodology to justify that arithmetic. This is a source-quality problem, not a fifth data point to reconcile against the table.

 A sixth figure exists, from a different kind of source entirely: the UK government's own 20 August 2025 press release states A7A5 "has moved $9.3bn on a dedicated crypto exchange in just four months." This is a government attribution, not a blockchain-analytics figure, covering roughly February to June 2025, a different window again from every figure above. It doesn't slot into the table and shouldn't be forced to; its existence, and the fact that it comes from a government source rather than an analytics provider, is the point worth noting.

 🔢

 Scenario 01 · Citing a volume figure

 The Borrowed Number

 The Borrowed Number

 ⚖️
 What do you do?Make the call

 You're drafting an internal risk memo on A7A5 exposure and need to cite a total volume figure. A colleague suggests using "$93.3bn processed" since it's the largest, most recent-sounding number and "gives leadership the full picture."

 AUse $93.3bn, it's the biggest figure and biggest is safest for a risk memo.
 BAdd all four figures together for a conservative combined total.
 CCite the specific figure that matches what the memo actually needs, naming its provider, measurement period, and object measured, and state explicitly that the other figures exist, measure different things, and shouldn't be summed with it.
 DAvoid citing any figure at all, since the numbers conflict.

 Sanctions Status

 "A7A5 is sanctioned" is not a precise statement

 The precision point this section exists to make: sanctions law designates persons, issuers, exchanges, individuals, not token contracts. Neither OFAC's nor OFSI's blocking-sanctions models treat the A7A5 token itself as a designated "person," and neither does the EU's, on that specific point. The EU restricts the token through an entirely different legal instrument: it lists A7A5 on Annex LIII, a crypto-asset transaction-ban list, structurally separate from the EU's own person-designation list under Regulation 269/2014. The EU is the only jurisdiction of the three with an instrument-level transaction ban reaching the token itself, but that ban is not, and should not be described as, a "designation" of the token as a person, including by the EU's own mechanism. Keep three ideas separate throughout: "the token is on Annex LIII, subject to a transaction ban" (EU only); "the token's issuer and ecosystem participants are designated as persons" (true, on differing entity lists, across OFAC, OFSI, and the EU); and these are legally distinct tracks even within the EU's own regime. Collapsing any of this into "A7A5 is sanctioned" loses exactly the distinction that determines what a screening system should actually flag.

 EntityOFAC (US)UKEUBasis

 A7A5 token itselfNot namedNot namedListed, Annex LIIIEU: transaction-ban list (Art. 5ba), a separate legal track from person-designation, not itself a "designation"

 Old Vector (issuer)DesignatedDesignated, 20 August 2025 (UK Sanctions List ref. RUS2985)DesignatedOFAC: material assistance to A7 (E.O. 13694). EU: Reg 269/2014 via 2025/2035, entity 645, 23 Oct 2025, "partially owned" financing structure with PSB Bank

 GrinexDesignatedDesignatedDesignated by nameOFAC: owned/controlled by Garantex (derivative). EU: Reg 269/2014 via 2025/2035, entity 650, 23 Oct 2025, named directly as "a crypto-currency exchange... major trading platform" for A7A5, confirmed against the regulation's own text, not inferred

 A7 LLCDesignatedDesignated, 20 May 2025 (UK Sanctions List ref. RUS2718)Designated by nameOFAC: material assistance to Garantex (direct finding). EU: Reg 269/2014 via 2025/2035, entity 683, 23 Oct 2025, named directly, "partially owned by PSB Bank," co-created A7A5

 A71 LLC / A7 Agent LLCDesignatedDesignated, 16 June 2026Designated, 23 July 2026 (Implementing Regulation 2026/1843, entries 952 and 953)OFAC: owned/controlled by A7 (derivative). UK date confirmed directly against the primary GOV.UK designation list for that date

 GarantexRe-designatedDesignated, 4 May 2022 (UK Sanctions List ref. RUS1421)Designated, 24 February 2025 (Implementing Regulation 2025/389, entry 541)OFAC: originally E.O. 14024 (2022), additionally E.O. 13694 (2025), dual basis

 MendeleevDesignatedDesignated, 26 May 2026No entry for Mendeleev found in the consolidated Regulation 269/2014 text checked (version of 16 November 2026, searched 28 December 2026)OFAC: E.O. 13694, as further amended, for being owned or controlled by, or having acted or purported to act for or on behalf of, directly or indirectly, Garantex. Treasury states these as alternative grounds and does not say which applies to each individual [1]. UK date confirmed directly against the primary GOV.UK designation list for that date

 Mira Serda, KaravatskyDesignatedNot found in the UK Sanctions List CSV checked (report date 23 December 2026, searched 28 December 2026 on the names and spellings in our evidence log)Not found in the consolidated Regulation 269/2014 text checked (version of 16 November 2026, searched 28 December 2026)OFAC: E.O. 13694, as further amended, for being owned or controlled by, or having acted or purported to act for or on behalf of, directly or indirectly, Garantex. Treasury states these as alternative grounds and does not say which applies to each individual [1]. Their UK status diverges from Mendeleev's on the lists checked, and is not assumed to match his. "Not found" means not found in that export on that date for those search terms. It is not a statement that the person is undesignated, or that no other measure applies

 Meer / CJSC TengricoinNot found in the SDN export checked (sdn.csv and alt.csv, retrieved 28 December 2026)Designated, 20 Aug 2025 (UK Sanctions List ref. RUS2984)Designated, 23 Apr 2026 (Implementing Regulation 2026/509, entry 725)UK and EU designations sit roughly eight months apart; this is a live, evolving picture across two of the three regimes, not a single static snapshot, and no hit was found in the OFAC export retrieved for this guide on 28 December 2026, which is a result for those search terms on that date and not proof that no OFAC measure exists

 Why the Meer row matters more than a footnote

 Meer is the practitioner-relevant example in this whole table, and it has kept moving. It was UK-designated in August 2025, EU-designated roughly eight months later in April 2026, and was not found in OFAC's Specially Designated Nationals list export (sdn.csv and the alias file alt.csv, downloaded and searched directly on 28 December 2026, rather than relying on the original press release's silence alone). That is a result for the search terms used on that date, not proof of no OFAC measure. A screening process that checks only OFAC, or infers that a UK or EU designation implies an equivalent US one, may fail to identify the direct UK or EU designation through SDN matching alone, and would have kept doing so even after the EU caught up. The correct practitioner response isn't to assume any one regulator is "more complete" or "usually first"; it's to check every applicable list independently, per entity, on a recurring basis, because the picture genuinely changes over time.

 The EU's different mechanism

 Article 5ba of Council Regulation (EU) No 833/2014, inserted by Council Regulation (EU) 2025/2033 and effective 25 November 2025, prohibits engaging, directly or indirectly, in any transaction involving a crypto-asset listed on Annex LIII, currently A7A5. This is structurally different from a person-designation: it restricts the instrument by adding it to a distinct list, not by naming a person. Separately, and on a different legal basis, Regulation (EU) No 269/2014, via Council Implementing Regulation (EU) 2025/2035 (23 October 2025), individually designates Old Vector (the issuer), A7 LLC, and Grinex as persons, each named directly in the regulation's own annex text, not merely described functionally, person-level designations distinct from the Annex LIII listing. No equivalent instrument-level ban exists under either the US or UK regimes verified for this guide.

 This also matters for enforcement in practice, not just classification. FATF's own reporting on stablecoin cross-chain activity notes that interoperability across blockchains can weaken an issuer's ability to freeze or blacklist a token where it circulates elsewhere as a wrapped or bridged representation. That FATF finding establishes a technical and architectural relationship, how issuer control mechanisms actually work across chains, not a legal interpretation of whether a wrapped or bridged token would fall within Article 5ba's own prohibition. Whether the EU's transaction ban, or any freeze request under the other regimes, actually reaches such a representation is a separate legal question this guide's sanctions research does not resolve, and FATF is not authority for that legal question regardless.

 🌍

 Scenario 02 · Cross-jurisdictional screening

 The Jurisdiction Gap

 The Jurisdiction Gap

 ⚖️
 What do you do?Make the call

 Your screening system flags a counterparty connected to "Meer" as a sanctioned entity, sourced from a UK Sanctions List check. A colleague at a US-only correspondent bank says their own OFAC SDN screening shows no hit and asks whether your alert is a false positive.

 ATell them it's a false positive, since the OFAC check is clean and OFAC is the more authoritative list.
 BExplain that both results are correct: Meer is officially designated by OFSI (via its operating entity, CJSC Tengricoin) but not designated by OFAC as of the sources checked, a genuine jurisdictional divergence, not a system error on either side.
 CAssume your own OFSI-based system is wrong and suppress the alert to match the OFAC result.
 DAssume the US colleague's OFAC screening tool is broken and recommend they replace it.

 Four Patterns

 Four patterns, four cards

 🔢
The Borrowed Number

 Four legitimate figures exist; picking the biggest one isn't rigour, it's a different kind of error.

 Risk
A single volume figure gets cited as though it were "the" number.

 Signal
Different providers, periods, and objects measured, all describing "A7A5 volume."

 Response
Name the provider, period, and object measured every time a figure is cited.

 👻
The Sanctioned Ghost

 A token can sit at the centre of a sanctions case without itself being a designated person anywhere but one jurisdiction.

 Risk
"A7A5 is sanctioned" gets used as shorthand for a precise legal position it doesn't describe.

 Signal
The token isn't named in OFAC's or OFSI's designation lists; only the EU restricts the instrument directly.

 Response
State whether a person is designated or the instrument is restricted, never both as one fact.

 🌍
The Jurisdiction Gap

 A clean OFAC check and a hit on the OFSI list can both be correct at the same time.

 Risk
One list's clean result gets treated as clearing an entity everywhere.

 Signal
Meer is OFSI-designated, not OFAC-designated, a real divergence, not a data error.

 Response
Check every applicable list independently; never infer one jurisdiction's status from another's.

 🚢
The Wrong Fleet

 Two unrelated Russia-linked sanctions-evasion networks share a research audience, not a connection.

 Risk
"Sanctions evasion infrastructure" reads as one story with interchangeable examples.

 Signal
Vessel-based evasion (Shadow Fleet) and crypto-based evasion (A7A5) both surface in the same searches.

 Response
Keep the two networks, actors, and evidence bases entirely separate in any write-up.

 Knowledge Check

 Five questions on the methodology, the sanctions status, and the Shadow Fleet distinction.

 1. Why shouldn't the $72bn TRM figure and the $39bn TRM figure be added together?

 A - They can be added; they measure the same thing over the same period
 B - They measure different objects, the A7A5 token specifically versus the broader A7 wallet cluster, even though both cover CY2025
 C - One figure is outdated and should be discarded
 D - TRM Labs has since retracted the $39bn figure

 2. Is the A7A5 token itself named as a designated "person" on the OFAC SDN list?

 A - Yes, directly
 B - No, OFAC's press release does not name the token as a blocked person anywhere; sanctions law designates persons, not token contracts
 C - Yes, but only as of the most recent update
 D - The question doesn't apply, OFAC doesn't cover crypto assets

 3. Which regime directly restricts the A7A5 token itself, as opposed to designating persons connected to it?

 A - OFAC (US)
 B - OFSI (UK)
 C - The EU, via Article 5ba's standalone transaction ban
 D - None of the three regimes restrict the instrument itself

 4. What does the Meer / CJSC Tengricoin example actually demonstrate?

 A - That OFAC's sanctions list is more complete than OFSI's
 B - That an entity can be officially designated by one regulator and not another at the same time, a genuine divergence requiring independent list checks, not an error
 C - That Meer was removed from OFAC's list after appeal
 D - That OFSI made a data entry mistake

 5. How does this guide's A7A5 network relate to FinCrimeRadar's Shadow Fleet guides?

 A - A7A5 is the crypto financing arm of the Shadow Fleet's tanker operations
 B - They're unrelated Russia-linked sanctions-evasion networks, one vessel-based and physical, one crypto-based, and shouldn't be conflated
 C - The Shadow Fleet guides have been superseded by this one
 D - Grinex operates both networks

 0/5

 Frequently Asked

 FAQ

 Is A7A5 sanctioned? +
 That question doesn't have a single correct one-word answer, which is exactly this guide's point. The token itself isn't a designated person under OFAC or OFSI; it is directly restricted under the EU's Article 5ba transaction ban. The issuer (Old Vector) and several exchange-network entities are officially designated under all three regimes. Answer the specific question, token or person, which jurisdiction, rather than reaching for "sanctioned" as a single label.

 If Grinex is designated by OFAC, is it automatically designated everywhere else? +
 No. Grinex is officially designated by both OFAC and OFSI in the sources checked for this guide, but designation decisions are made independently by each jurisdiction, on its own legal basis and its own timeline. Never infer one jurisdiction's designation status from another's; check each list directly.

 Why does it matter that Old Vector's designation is a "direct finding" while others are "derivative"? +
 Because the underlying conduct alleged is different. A direct finding (Old Vector providing material assistance to A7; A7 providing material assistance to Garantex) describes conduct by that entity itself. A derivative finding (Grinex being owned or controlled by Garantex; A71 and A7 Agent being owned or controlled by A7) describes a corporate-structure relationship to an already-designated entity, not new conduct by the entity itself. Both result in designation, but a practitioner assessing risk elsewhere in a corporate structure should know which type of finding they're relying on.

 Does the EU's Article 5ba ban reach a wrapped or bridged version of A7A5 on another blockchain? +
 Not confirmed either way in the material verified for this guide. FATF's own reporting notes that cross-chain interoperability can weaken an issuer's ability to freeze or blacklist a token once it circulates elsewhere as a wrapped representation, and the same structural question applies to a transaction ban. This is a token-topology question that needs checking against the specific bridge and wrapped-token architecture involved, not an answer this guide's sanctions research resolves on its own.

 Quick Reference

 At a glance

 Four patterns, the risk that makes each one look routine, the signal that gives it away, and the response that fits.

 💾 Save as image

 🔢
The Borrowed Number

 Four legitimate figures exist; picking the biggest isn't rigour.

 Risk
A single figure cited as "the" number.

 Signal
Different providers, periods, objects measured.

 Response
Name provider, period, and object every time.

 👻
The Sanctioned Ghost

 A token can be central to a case without being a designated person almost anywhere.

 Risk
"Sanctioned" used as shorthand for a precise legal position.

 Signal
Not named on OFAC/OFSI lists; only EU restricts the instrument.

 Response
State person-designation and instrument-restriction separately.

 🌍
The Jurisdiction Gap

 A clean OFAC check and an OFSI hit can both be correct at once.

 Risk
One list's clean result treated as clearing everywhere.

 Signal
Meer is OFSI-designated, not OFAC-designated.

 Response
Check every applicable list independently.

 🚢
The Wrong Fleet

 Two unrelated networks share a research audience, not a connection.

 Risk
"Sanctions evasion infrastructure" reads as one interchangeable story.

 Signal
Vessel-based and crypto-based evasion surface in the same searches.

 Response
Keep the two networks entirely separate in any write-up.

 Evidence and Methodology

 Primary sources

 Volume figures, entity designations, and regulatory mechanisms were checked directly against the primary releases below on 30 August 2026, not against secondary summaries alone, except where a specific entry says otherwise. Where a fact rests only on secondary corroboration, that is stated in the text at the point it's used, not implied by its presence in this list.

 US Department of the Treasury (OFAC), Treasury Sanctions Network Providing Revenue for Russia's War Machine, 14 August 2025.

 OFAC Specially Designated Nationals list, complete current export, downloaded and searched directly 30 August 2026.

 UK Government (FCDO), UK targets sanctions circumvention and crypto networks exploited by Russia, 20 August 2025.

 UK Government, List of Russia sanctions designations, 26 May 2026.

 UK Government, List of Russia sanctions designations, 16 June 2026.

 Council of the European Union, press release on the 19th sanctions package, 23 October 2025.

 Council Implementing Regulation (EU) 2025/2035 of 23 October 2025, EUR-Lex, full annex text.

 TRM Labs, 2026 Crypto Crime Report, 28 January 2026.

 TRM Labs, Stablecoins at Scale: Broad Adoption and Highly Concentrated Illicit Networks, 17 February 2026.

 TRM Labs and the Open Source Centre, The A7 Leaks: TRM's On-Chain Analysis of Russia's Cryptocurrency Connections, 12 June 2026.

 Chainalysis, 2026 Crypto Crime Report, 5 March 2026.

 FATF, Targeted Report on Stablecoins and Unhosted Wallets – Peer-to-Peer Transactions, March 2026.

 FinCrimeRadar, Vessel Sanctions Fundamentals: What the Shadow Fleet Actually Is and The Shadow Fleet Investigation Playbook, 24 August 2026.

 UK Sanctions List (CSV export, report date 23 December 2026), FCDO, downloaded 28 December 2026 (16:36 UTC), SHA-256 35b215bf...05d7c.

 EU Financial Sanctions Database (consolidated list, file generated 16 December 2026), European Commission, downloaded 29 December 2026 (SHA-256 af6edb08...434a). It replaces the file generated 27 November 2026 that was downloaded on 6 December 2026. The file hash matched in an independent review, whose own searches across all 8,009 entities reproduced the relevant findings; no independent download was performed.

 Council Regulation (EU) 2025/2033 of 23 October 2025 (Article 5ba and Annex LIII, A7A5), EUR-Lex.

 Council Implementing Regulation (EU) 2026/1843 of 23 July 2026 (A7 Agent LLC, entry 952; A71 LLC, entry 953), EUR-Lex.

 Council Implementing Regulation (EU) 2026/509 of 23 April 2026 (CJSC TengriCoin, entry 725), EUR-Lex.

 Council Implementing Regulation (EU) 2025/389 of 24 February 2025 (Garantex, entry 541), EUR-Lex.

 Consolidated text of Council Regulation (EU) No 269/2014, version of 16 November 2026, EUR-Lex, retrieved 28 December 2026 (16:37 UTC), SHA-256 5ad65109...2db98. Consolidated texts are a documentation tool and not the authentic legal text, which is the Official Journal acts in sources 16 to 19 and 21.

 Council Implementing Regulation (EU) 2025/1434 of 15 July 2025 (Moldova-related restrictive measures; lists "A7 OOO (A7 LLC)" under legal persons, listing dated 15 July 2025), EUR-Lex Official Journal text, read 28 December 2026.

 Status checks. The sanctions statuses in the table were first checked on 6 December 2026 and the list evidence was refreshed on 28 December 2026 against the OFAC SDN export (sdn.csv and alias file alt.csv) [2], the UK Sanctions List CSV (report date 23 December 2026) [14], and the consolidated Regulation 269/2014 (version of 16 November 2026) [20], alongside the EU consolidated financial sanctions file (generated 16 December 2026, downloaded 29 December 2026) [15] and the Official Journal texts of the regulations cited [7] [16] [17] [18] [19]. A status can change after those dates, so check each list directly before relying on this table. Where the table says "not found", that is a search result for the names and spellings we tried in that export on that date, not a statement that no designation exists. The EU Financial Sanctions Database is a convenience file and is not the legal text; the regulations are. Two further points were checked in the Official Journal texts on 28 December 2026. A7 LLC also appears under a separate Moldova-related EU regime (Implementing Regulation (EU) 2025/1434, listing dated 15 July 2025), which this guide does not analyse. The A71 and A7 Agent entries are in Council Implementing Regulation (EU) 2026/1843 of 23 July 2026 (entries 953 and 952), the reference used in this guide; the 27 November file labels those entries with a different instrument number, and that file was not re-downloaded, so the Official Journal text governs.

 Continue Reading

 Related topics

 Systemic Stablecoins: The Joint Bank of England and FCA Regime, whether an issuer's own regulatory status changes what a sanctions-evasion investigation can actually establish against it.

 Stablecoin Financial Crime: Unhosted Wallets, P2P Transfers and the Visibility Gap, the same layered-wallet visibility gap this guide's own network traces through, generalised beyond one sanctions case.

 Freezing a Stablecoin: What Actually Happens, what happens once a sanctions designation like the ones catalogued here actually triggers an issuer's freeze authority.

 The Actual Skill

 Precision is the whole job here.

 A7A5 rewards careful practitioners and punishes sloppy ones. The volume figures are all legitimate and all easy to misuse. The sanctions status is real and precise, and gets flattened into something less useful every time someone says "A7A5 is sanctioned" instead of naming which entity, which regulator, which mechanism.

 ← Back

 Systemic Stablecoins

 4 of 6 in the Stablecoin Series

 Next →

 Freezing a Stablecoin →

 Contents

 Primer
 Not the Shadow Fleet
 Methodology
 01 · The Borrowed Number
 Sanctions Status
 02 · The Jurisdiction Gap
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
