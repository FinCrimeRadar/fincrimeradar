# Tranche regulatory remediation record, 30 December 2026

Base: main `50fe5f8`. Scope: six pages from the founder tranche (rows 4 to 9 of `docs/FOUNDER_FINAL_DECISION_SHEET.md`). Status: **corrections applied by Claude Code, not independently reviewed.** No reviewer outcome, founder approval or advertising change is recorded here.

The six `*-external-review-package.md` files were deliberately left unchanged. They embed page text from `50fe5f8`, which predates these corrections. The independent batch review should be run against the corrected page text at the merge SHA, using the ledger claims on that SHA, not against the package text. The money mule review must also cover `js/money-mule-case-file-data.js` (see `money-mule-or-victim-case-file-interactive-data-evidence.md`).

## Correction and evidence table

| Page | Correction | Primary source read | Ledger claim IDs touched |
| --- | --- | --- | --- |
| Failure to prevent fraud essay | s202 parent test stated with thresholds (turnover over £36m net or £43.2m gross, balance sheet over £18m net or £21.6m gross, over 250 employees, two of three, preceding financial year, aggregated under s201); separated from s199(2) subsidiary liability; s199(8) route and omission of s199(1)(b) stated; service-recipient limb now includes the subsidiary undertaking reference; s199(3) victim exclusion tied to 199(1)(b); scenario one no longer cites s202; JS source panel 8 synchronised, source 9 panel added; Evri wording unchanged | ECCTA ss199, 202 (legislation.gov.uk) | `large-organisation-group-aggregation.018`, `subsidiary-route-199-2.005` |
| Money mule case file | Methodology says FCA, Cifas and FOS sources are used directly in decision reasoning; WCAG 2.2 AA stated as a design target, not demonstrated compliance; interactive data file named as review evidence | Page, `js/money-mule-case-file-data.js` | `wcag-baseline.001` and notes on `fca-nfd-evidence-standard.001`, `cifas-nfd-principles.001`, `fos-fraud-markers-framing.001` |
| AML guide part 1 | s333A both limbs, regulated-sector origin, relevant recipients and 333B to 333D exclusions; TA s21A three conditions, exceptions and penalty; SI 2026/621 commencement split (reg 34A and 36(b) 1 Feb 2027, Schedule 6B 25 Oct 2027); FG25/3 exclusions including the in-another-capacity exception and exceptional case rule; SAR Portal statement corrected to Portal or API; 872,048 kept as a labelled 2023/24 figure with pointer to Part 2 | POCA ss333A to 333D (browser read), TA s21A, SI 2026/621, FG25/3 PDF | `poca-s333a-subsections-penalty.005`, `ta2000-s21a-disclosure.007`, `mlr-2026-si-in-force.011`, `fg25-3-pep-exclusions.003`, `nca-sars-figure-2023-24.012` (note), new `sar-routes-portal-api.026`, `reg-34a-commencement.027` |
| Scam compound guide | Reg 33(2) exception stated (applies to 33(1)(b) only); reg 34A not presented as in force; nearly USD 500bn attributed to the FATF 1 July 2026 publication with no claim of independent methodology; UNODC figures kept as dated attributed estimates and marked as not re-checked on 30 Dec 2026 | MLR 2017 reg 33, SI 2026/621 | `mlr-reg33-edd-mandatory.001`, `fatf-global-estimate.001`, notes on both UNODC claims |
| Information sharing guide | s189(1)(e) and (f) qualified to personal data; civil liability protection limited to liability to the person the information relates to and subject to s189(10); both s333A limbs completed; s339ZB(2) origin and recipient conditions added; no requirement that both institutions hold the suspicion; s339ZD(7) senior officer alternative added | ECCTA ss188, 189, POCA ss333A, 339ZB, 339ZD | `eccta-indirect-sharing.005`, `poca-333a-tipping-off.023`, `poca-339zb-conditions.026`, `poca-339zd-339ze-effect.027` |
| Gambling white label guide | LCCP 1.1.2 described as a social responsibility code provision with its three contract terms; 12.1.1 scope (all operating licences except gaming machine technical and gambling software) distinguished from 12.1.2 (remote casino, equipment outside GB); FSB described as a £600,000 payment towards the National Strategy, three third-party websites, £282,000 spent over 18 months; annual review removed from the FSB announcement and kept as practitioner guidance; PPB £2m described as a four-licensee social responsibility settlement; announcement dates distinguished from decision dates; anonymised 2026 finding no longer treated as a later incident or recurring chronology | UKGC FSB and PPB announcements, LCCP 1.1.2, 12.1.1, 12.1.2 | `lccp-1-1-2-third-party.009`, `fsb-technology-fine.011`, `paddy-power-betfair-fine.007`, `h2-2025-enforcement-count.008` (note), new `lccp-12-1-1-12-1-2-scope.012` |

Ledger: 1,030 claim IDs preserved, 3 added (1,033 entries: 958 verified, 54 retained as estimates, 21 removed).

## Claims flagged for manual external adversarial review (CLAUDE.md section 7)

1. Essay: s202 thresholds and aggregation; the s199(2) versus s199(8) distinction and the statement that 199(3) has no work to do on the 199(8) route.
2. AML part 1: both s333A limbs and the exclusion summary; TA s21A conditions; SI 2026/621 commencement split; FG25/3 PEP exclusions.
3. Scam compound: reg 33(2) scope (33(1)(b) only) and the three conditions; 34A commencement.
4. Information sharing: s189(1)(e) and (f), s189(10), s339ZB(2) conditions, s339ZD(7).
5. Gambling: LCCP 1.1.2 classification and contract terms; 12.1.1 versus 12.1.2 scope; FSB and PPB descriptions.

## Remaining claim-level verification gaps

- FATF 1 July 2026 publication and the two UNODC reports were not re-read on 30 December 2026 (the FATF site is not scriptable here and UNODC was not re-accessed). Their ledger `verifiedOn` dates are unchanged and carry a note saying so.
- The Commission's pages for FSB, PPB and LCCP were read directly on 30 December 2026. The anonymised Section 9 finding in the 2026 risk assessment was not re-read, so the page records no date for it.
- The AML part 1 SAR routes claim cites the NCA annual report publications and relies on the Part 2 verified channel split; no percentage is stated in Part 1.
- The AML part 1 Regulation 35(9)(b) and 35(3A) statements were not re-checked in this pass.

## Final bounded correction round (independent review of cad926f)

Source of the review outcome: reported by the founder in chat on 30 December 2026. It was not produced by FinCrimeRadar tooling, and the reviewer name and review time are not recorded here because they were not supplied. Reported outcome: the failure to prevent fraud essay and the money mule case file PASS on the reviewed corrections and are not reopened; bounded corrections were requested for the other pages and are applied in this PR.

| Page | Correction applied |
| --- | --- |
| AML part 1, AML part 2, PEP guide part 1 | TA 2000 s21A(5A) three cumulative conditions (AML part 1 and ledger .007; SAR part 3 already matched). Regulation 35(9)(b) described as the longer risk-based period only, with the documentation expectation attributed to FG25/3. Regulation 35(3A) lower starting point and less extensive EDD where no enhanced risk factors are present. Vice Admiral, Lieutenant General and Air Marshal guidance restricted to UK positions. PEP guide part 1 not-a-PEP table and quiz q2 options and feedback aligned with FG25/3 wording (central government boards, in another capacity exception). SI 2026/621 regulation 37 split commencement per regulation 1(5). AML part 1 UKFIU callout no longer says no SAR breakdown is published and points to the channel figures in Part 2. |
| Scam compound | The nearly USD 500bn figure is described as an estimate cited by FATF (linking to the Global Anti-Scam Alliance), not as an estimate FATF calculated. Hero stat label, section heading, source entry and ledger fatf-global-estimate.001 updated. Methodology limitation and dated UNODC estimates preserved. |
| Information sharing | Section 189(2) (sender A) and 189(5) (intermediary B) separated. Civil liability protection described as liability to the person the information relates to, subject to 189(10). Section 333A first limb now names an authorised NCA officer and the regulated-sector origin of both the reported information and the information on which the later disclosure is based. Reading time and Knowledge Hub card minutes realigned (54). |
| Gambling white label | LCCP 1.1.2 described as accountability plus mandatory contract terms with the dispute resolution qualification and the licensee's reasonable opinion condition; ownership, funding and partner verification labelled as risk-based practitioner controls. FSB banner distinguished from unauthorised access to copyrighted content. The H2 2025 figure reframed as 12 operator-related enforcement announcements. LCCP 12.1.1 and 12.1.2 cited directly (new sources 12 and 13). |

Ledger: all 1,033 claim IDs preserved; ten entries updated at text level. No founder approval recorded, no advertising eligibility change, no AdSense resubmission.

Claims flagged again for manual external review (CLAUDE.md section 7): s21A(5A) conditions; regulation 35(3A), 35(9)(b) versus FG25/3 attribution; SI 2026/621 regulation 1(5) split for regulation 37; ECCTA 189(2) versus 189(5) allocation; POCA 333A first limb origin conditions; LCCP 1.1.2 contract terms and the 12.1.1 and 12.1.2 scope statements.
