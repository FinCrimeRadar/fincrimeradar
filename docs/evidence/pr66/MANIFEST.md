# PR 66 evidence (captured 29 December 2026)

## ACFCS CFCS pricing (https://www.acfcs.org/certification-pricing)
Captured in own headless Chrome. Page text and full-page screenshots for three states (default non-member, member selector Yes, member plus government agency Yes).
- acfcs.json (page text, three states): sha256 8523ad5fd4f63371dad692f9eb69184140452ccbd3a2d03b74249b8a95786e1b
- acfcs_base.png: sha256 c527d25450895dbafd7b82e2b907a6e54a29e6749746defa87c6e0ceb5b8915d (Self-Study $1,625, Accelerator $2,200)
- acfcs_member.png: sha256 f05e355534e4e70ed0daee79a05dce3c6436fc083ba970c1784c96c0c22e1e6b ($1,395 and $1,990)
- acfcs_govt.png: sha256 c15f713324c5ec6f523f57753e713dd6330b1796eef6557bde44332e8562ab9f (member plus government: $1,045 and $1,640)

## EU consolidated financial sanctions file
Downloaded from https://webgate.ec.europa.eu/fsd/fsf (xmlFullSanctionsList_1_1), generationDate 2026-12-16T17:36:34+01:00, globalFileId 267728, 8,009 entities, 32,532,294 bytes.
- eu.xml sha256: af6edb0865138980c1c556cc32e0572da2fd8d9fef3d4cecc9555428f13a434a
- The 32 MB export is saved outside the repository at C:\Pratik\FinCrime\adsense-editorial-remediation\eufsf\eu.xml and is not committed, to keep the repository and deploy surface small. Re-download and compare the hash to verify.
- eu_fsf_search_results.txt (name search over every alias): sha256 849b04c3d2a76a91cd780d2db180a7eaf55c8edb9c0e95240a0ce44805021a9c
- Official Journal text of Implementing Regulation (EU) 2026/1843 rendered from EUR-Lex (CELEX 32026R1843): sha256 2b70fb3f2d511030538e4f8aa1ab69765a1018848ea9d6d727177491610f96a2 (entries 952 A7 Agent and 953 A71, 23.7.2026). Saved outside the repository with the export.
