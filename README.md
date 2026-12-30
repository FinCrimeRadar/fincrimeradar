# FinCrimeRadar 🛡️

**Free, open-source financial crime education platform.**

FinCrimeRadar is a free educational platform for compliance students and professionals who want to understand how real-world financial crime controls work: practitioner-written guides, interactive investigation training, and the thinking behind sanctions, PEP and adverse media screening.

🌐 **Live at:** [fincrimeradar.org](https://fincrimeradar.org)

---

## What's live

| Feature | Status |
|---|---|
| 🛡️ Sanctions screening tool | ⏸ Currently paused |
| 🔍 PEP screening tool | ⏸ Currently paused |
| 📰 Adverse media monitoring tool | ⏸ Currently paused |
| 📚 AML Knowledge Hub (practitioner-written guide series) | ✅ Live |
| 🧪 Scenario Lab (interactive investigation trainer) | ✅ Live |
| ⚙️ Public API with docs | 🔜 Planned |

### Screening tool (currently paused)

The name screening tool is paused and is not accepting searches. It was built on [OpenSanctions](https://www.opensanctions.org) data plus adverse media sourced via GDELT, with adjustable fuzzy-match thresholds. Nothing on the live site should be read as offering sanctions, PEP or adverse media screening while the tool is paused. See the [Terms of Service](https://fincrimeradar.org/terms.html) and the [Methodology](https://fincrimeradar.org/methodology.html) page.

### Knowledge Hub

Practitioner-written guides covering UK AML compliance in depth:

- **UK AML Compliance: The Complete Guide** (3 parts)
- **PEP Screening Handbook** (3 parts)
- **Suspicious Activity Reports: The Complete Guide** (3 parts)
- **FATF: The Practitioner's Handbook** (2 parts)
- **The MLRO Handbook** (2 parts)
- **The Crypto Guide** (6 parts)
- Standalone long-form guides: Screening Alert Survival Guide, Transaction Monitoring Guide, KYC Onboarding Dilemma, Sanctions Compliance Guide

### Scenario Lab

A free, interactive investigation trainer with two modules:

- **KYC/KYB** — build out the ultimate beneficial ownership tree, screen each entity against sanctions and PEP data, and reach a disposition decision.
- **Fraud Detection** — account events play back one at a time with a live risk signal, testing judgement under incomplete information rather than pattern-matching a fully assembled case file.

Every case is authored specifically for the tool, not adapted from a public enforcement action.

---

## Tech stack

- **Backend:** Python + FastAPI, in a separate repo, [fincrimeradar-api](https://github.com/FinCrimeRadar/fincrimeradar-api)
- **Screening engine:** OpenSanctions API + fuzzy matching (rapidfuzz), adverse media via GDELT
- **Frontend:** HTML/CSS/JS (no framework, this repo)
- **Hosting:** Vercel (frontend) + Render (API)

---

## Roadmap

- [x] Domain registered
- [x] Landing page live
- [x] GitHub repo set up
- [x] Sanctions screening engine
- [x] PEP screening
- [x] Adverse media monitoring
- [x] Knowledge hub
- [x] Scenario Lab investigation trainer
- [ ] Wire Scenario Lab to the live fincrimeradar-api backend (currently runs on local case data)
- [ ] Public API with docs for external developers

---

## Contributing

This project is being built in public. Contributions, feedback, and ideas are welcome.

Open an issue or reach out at [hello@fincrimeradar.org](mailto:hello@fincrimeradar.org)

---

## Support this project

FinCrimeRadar is free to read and does not currently serve advertising. It accepts voluntary sponsorship through [GitHub Sponsors](https://github.com/sponsors/FinCrimeRadar). Any future monetisation will be disclosed in the Editorial Standards and Privacy Policy before it begins.

---

## Disclaimer

FinCrimeRadar is an **educational tool** only. Results are for learning purposes and should not be used as a substitute for regulated compliance screening solutions. Always verify against official sanction list sources for compliance decisions.

---

## Licence and what it covers

**Source code: MIT.** The source code in this repository is licensed under the [MIT Licence](LICENSE), copyright FinCrimeRadar Ltd. That means the JavaScript, stylesheets, serverless functions (`api/`), build, validation and test tooling (`scripts/`, `tests/`), and configuration files, and the page markup, scripts and styles inside the HTML files. You may use, copy, modify and distribute that code under the licence terms.

**Not covered by the MIT Licence: all rights reserved.** (Summary below; the full scope statement is in [NOTICE.md](NOTICE.md).) Copyright in the original articles, guides, scenarios, tables, figures and illustrations, editorial assets (including drafts, the verification ledger, images, diagrams, social cards and photographs), and the FinCrimeRadar name, logo and branding remains with FinCrimeRadar Ltd. This includes the text and other editorial content inside the HTML pages. Copying or republishing that material needs prior written consent (see the [Terms of Service](https://fincrimeradar.org/terms.html)). The licence gives no right to use the FinCrimeRadar name or branding.

**Third-party data and assets.** Data, fonts, images and other material from third parties keep their own licences and terms, including OpenSanctions and other public data sources. Nothing here relicenses them. The screening API lives in a separate repository, [fincrimeradar-api](https://github.com/FinCrimeRadar/fincrimeradar-api), which carries its own licence terms.
