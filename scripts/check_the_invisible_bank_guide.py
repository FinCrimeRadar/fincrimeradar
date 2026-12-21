#!/usr/bin/env python3
"""Static contract check for The Invisible Bank: Investigating Professional Money Laundering Networks only.

Run: python scripts/check_the_invisible_bank_guide.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = "the-invisible-bank-guide"
PAGE = ROOT / f"{SLUG}.html"
SCRIPT = ROOT / "js" / f"{SLUG}.js"
GRADE_LABELS = {"best": "Best supported", "incomplete": "Incomplete", "unsupported": "Unsupported on the facts"}
EXPECTED_OPTION_GRADES = {
    "scenarioa": {"a": "unsupported", "b": "incomplete", "c": "best"},
    "scenariob": {"a": "unsupported", "b": "incomplete", "c": "best"},
    "counterfactual": {"a": "unsupported", "b": "best", "c": "unsupported"},
}
QUIZ_KEY = ["b", "a", "c", "a", "b", "c"]
CARD_IDS = ["shared-door", "inflated-edge", "missing-piece", "familiar-face", "frozen-theory"]
IMAGES = {
    "the-invisible-bank-hero": (73168, 30532),
    "the-invisible-bank-partial-view": (83656, 32246),
    "the-invisible-bank-family-context": (125872, 54220),
}
SOURCE_COUNT = 8
LEDGER_SUFFIXES = ["pml-service", "varied-clients", "nca-outsourcing", "destabilise-scope", "authority-system",
                   "lawful-value-transfer", "inclusion-calibration", "msb-sector-context", "hmrc-legitimate-use",
                   "ongoing-monitoring-guidance", "reporting-guidance", "hmrc-guidance-scope"]
PRIVATE_MARKERS = ["FCR_G01", "R0", "acceptance test", "drafting note", "X01", "S01", "S02", "REVIEW HOLD", "handoff", "TODO"]
ISSUES: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        ISSUES.append(message)


def main() -> int:
    html = PAGE.read_text(encoding="utf-8")
    js = SCRIPT.read_text(encoding="utf-8")
    text = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.S | re.I)
    visible = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text))

    # Punctuation and internal labels
    require(not re.search("[\\u2013\\u2014]", html + js), "en or em dash present")
    for marker in PRIVATE_MARKERS:
        if marker in ("R0", "S01", "S02", "X01"):
            require(not re.search(rf"\b{marker}\d*\b", visible), f"internal label {marker} on the public page")
        else:
            require(marker.lower() not in visible.lower(), f"internal marker {marker!r} on the public page")

    # Structure
    require(len(re.findall(r"<h1\b", html)) == 1, "exactly one h1 required")
    require(html.count('id="main-content"') == 1, "main landmark id")
    ids = re.findall(r'\sid="([^"]+)"', html)
    require(len(ids) == len(set(ids)), f"duplicate ids: {sorted({i for i in ids if ids.count(i) > 1})}")
    for href in set(re.findall(r'href="#([^"]+)"', html)):
        require(href in ids, f"anchor #{href} has no target")
    sections = re.findall(r'<section class="ib-section[^"]*" id="([^"]+)"', html)
    order = ["question", "pml", "view", "naf", "scenario-one", "inclusion", "scenario-two", "record",
             "knowledge-check", "faq", "sources", "related", "patterns"]
    require(sections == order, f"section order differs from the contract: {sections}")
    require(html.index('id="saveFrameworkImage"') > html.index('id="related"'), "export must follow related reading, at the end")

    # Decisions: three forms, keys and grades
    forms = re.findall(r'<form class="ib-choice" data-decision-form data-scenario-id="(\w+)"', html)
    require(forms == list(EXPECTED_OPTION_GRADES), f"decision forms {forms}")
    for sid, grades in EXPECTED_OPTION_GRADES.items():
        radios = re.findall(rf'name="{sid}-decision" value="(\w)" data-grade="(\w+)" data-grade-label="([^"]+)"', html)
        require({v: g for v, g, _ in radios} == grades, f"{sid} option grades {radios}")
        require(all(GRADE_LABELS[g] == lab for _, g, lab in radios), f"{sid} grade labels")
        blocks = re.findall(rf'id="optfb-{sid}-(\w)" data-option="\w" data-grade="(\w+)"', html)
        require({v: g for v, g in blocks} == grades, f"{sid} analysis blocks {blocks}")
        block_html = html[html.index(f'data-optfb-for="{sid}"'):]
        block_html = block_html[:block_html.index('<div class="ib-record"') if sid != "counterfactual" and '<div class="ib-record"' in block_html else len(block_html)]
        for letter in "abc":
            seg = re.search(rf'id="optfb-{sid}-{letter}".*?(?=id="optfb-|\Z)', block_html, re.S)
            require(bool(seg) and all(f"<h4>{h}</h4>" in seg.group(0) for h in ("Source", "Application", "Action")),
                    f"{sid}/{letter} lacks Source, Application and Action")
    body = html[html.index("</style>"):]
    require(len(re.findall(r'<input type="radio"[^>]*data-grade="best"', body)) == 3, "exactly one best radio per decision")

    # Fixed facts
    for fid in ("A1", "A2", "A3", "A4", "A5", "A6", "B1", "B2", "B3", "B4", "B5"):
        require(f"{fid} |" in html or f"<strong>{fid}.</strong>" in html, f"fact {fid} missing")
    require("No payment from P to R is depicted" in visible, "Scenario B snapshot must not depict a P to R payment")
    require("Fictional exercise" in visible and "AI-generated" in visible, "fiction and AI labels must stay visible")

    # Quiz
    correct = []
    for n in range(1, 7):
        group = re.findall(rf'name="q{n}" value="(\w)"( data-correct="true")?', html)
        require(len(group) == 3, f"q{n} needs three options")
        correct.append(next((v for v, c in group if c), None))
    require(correct == QUIZ_KEY, f"quiz key {correct}")
    require("name=\"q7\"" not in html, "six questions only")
    require("Question 6." in html, "answer notes for all six questions")

    # Cards: five inline plus five closing, identical
    inline = re.findall(r'<div class="ib-pattern" data-pattern-id="([\w-]+)">', html)
    closing = html[html.index('id="ibClosingPatterns"'):]
    closing_ids = re.findall(r'data-pattern-id="([\w-]+)"', closing)
    require(closing_ids == CARD_IDS, f"closing cards {closing_ids}")
    require(inline == CARD_IDS + CARD_IDS, f"inline then closing cards must repeat the same five in order: {inline}")
    for cid in CARD_IDS:
        copies = re.findall(rf'<div class="ib-pattern" data-pattern-id="{cid}">.*?</dl></div>', html, re.S)
        require(len(copies) == 2 and copies[0] == copies[1], f"card {cid} differs between inline and closing copies")
        require(all(w in copies[0] for w in ("<dt>Risk</dt>", "<dt>Signal</dt>", "<dt>Response</dt>")), f"card {cid} lacks Risk, Signal and Response")

    # Sources and ledger
    srcs = re.findall(r'<li id="source-(\d+)">', html)
    require(srcs == [str(i) for i in range(1, SOURCE_COUNT + 1)], f"sources {srcs}")
    cited = {int(n) for n in re.findall(r'href="#source-(\d+)"', html)}
    require(cited == set(range(1, SOURCE_COUNT + 1)), f"cited sources {sorted(cited)}")
    ledger = json.loads((ROOT / "verification-ledger.json").read_text(encoding="utf-8"))
    mine = {e["claimId"]: e for e in ledger if e["guide"] == SLUG}
    require(sorted(mine) == sorted(f"{SLUG}.{s}.001" for s in LEDGER_SUFFIXES), f"ledger ids {sorted(mine)}")
    for e in mine.values():
        require(e["status"] == "verified", f"{e['claimId']} status {e['status']}")
        require(bool(e.get("source")), f"{e['claimId']} lacks a source")
    methodology = visible[visible.index("Sources and methodology"):]
    require(not re.search(r"(?i)independently verified|multiple independent|peer.reviewed", methodology), "methodology must not overstate verification")
    require("Before publication this draft requires" not in visible, "internal drafting sentence leaked")

    for n, pdf in ((1, "Professional-Money-Laundering.pdf.coredownload.pdf"), (2, "pml-underground-banking-hawala-fatf-report-2026.pdf.coredownload.pdf")):
        entry = re.search(rf'<li id="source-{n}">.*?</li>', html, re.S).group(0)
        require(pdf in entry and "Pinpoints used" in entry and "not re-read" not in entry, f"source {n} needs the direct PDF link and pinpoints")
    require("not re-read" not in html and "were not re-read" not in html, "obsolete implementation-session statement present")
    require("external AI-assisted review" in visible and not re.search(r"(?i)one external reviewer|an independent reviewer", visible), "FATF PDF reading must be described as an external AI-assisted review")
    require(visible.count("Documented payments to Service M") == 2, "both Snapshot A relationships must name Service M as the payee")
    # Images
    for base, (big, small) in IMAGES.items():
        for suffix, size in (("1440", big), ("768", small)):
            f = ROOT / f"{base}-{suffix}.webp"
            require(f.exists() and f.stat().st_size == size, f"{f.name} missing or changed")
    require(sum((ROOT / f"{b}-{s}.webp").stat().st_size for b in IMAGES for s in ("1440", "768")) <= 1_600_000, "image budget")
    hero = re.search(r"<img src=\"/the-invisible-bank-hero-1440\.webp\"[^>]*>", html)
    require(bool(hero) and 'loading="eager"' in hero.group(0) and 'fetchpriority="high"' in hero.group(0)
            and 'width="1440" height="810"' in hero.group(0) and "768w" in hero.group(0), "hero image attributes")
    for base in list(IMAGES)[1:]:
        tag = re.search(rf"<img src=\"/{base}-1440\.webp\"[^>]*>", html)
        require(bool(tag) and 'loading="lazy"' in tag.group(0) and 'width="1440" height="810"' in tag.group(0) and "alt=" in tag.group(0), f"{base} image attributes")
    require(len(re.findall(r"<figcaption>AI-generated editorial illustration", html)) == 3, "three AI-generated captions")
    social = ROOT / f"{SLUG}-social-card.png"
    require(social.exists() and social.stat().st_size <= 400_000, "social card missing or over budget")

    # Metadata parity
    require(f'<link rel="canonical" href="https://fincrimeradar.org/{SLUG}.html">' in html, "canonical")
    title = "The Invisible Bank: Investigating Professional Money Laundering Networks"
    require(f"<title>{title} | FinCrimeRadar</title>" in html and f'og:title" content="{title}"' in html, "title parity")
    blocks = re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', html, re.S)
    require(len(blocks) == 2 and all(json.loads(b) for b in blocks), "structured data must parse")
    article = json.loads(blocks[0])
    require(article["headline"] == title and article["datePublished"] == article["dateModified"], "Article schema parity")
    mins = re.search(r"(\d+) min read", html).group(1)
    hub = (ROOT / "knowledge.html").read_text(encoding="utf-8")
    card = re.search(rf'<a href="/{SLUG}\.html" class="kh-article-card".*?</a>', hub, re.S)
    require(bool(card) and f"{mins} MIN" in card.group(0) and "Network Attribution" in card.group(0) and 'data-cats="aml-programme"' in card.group(0), "Knowledge Hub card")
    require(f"/{SLUG}.html" in (ROOT / "sitemap.xml").read_text(encoding="utf-8"), "sitemap entry")
    relations = json.loads((ROOT / "content-relations.json").read_text(encoding="utf-8"))
    require(len(relations.get(SLUG, [])) == 4 and all((ROOT / f"{r}.html").exists() for r in relations.get(SLUG, [])), "content relations")
    manifest = json.loads((ROOT / "data" / "content_manifest.json").read_text(encoding="utf-8"))
    rec = next((p for p in manifest["pages"] if p["source_file"] == f"{SLUG}.html"), None)
    require(visible.count("sectors HMRC supervises") >= 3 and "govern" in visible, "HMRC applicability statement must be present and cite source 8")
    require("FCA" not in visible, "no standalone statement about who supervises banks")
    require("is not indicative" not in visible and "for its duration" not in visible, "wording must match the ledger claims for FATF paragraphs 201 to 203 and HMRC monitoring")
    require(len(re.findall(r'<h3[^>]*>\s*(?:Stage \d\.)?\s*(?:Define the observation|Set competing|Evaluate relationship|Reconcile contradictions|Make a bounded|Challenge and reassess)', html)) == 6, "each NAF stage may appear once as a heading")
    require(bool(rec) and rec["adsense_eligible"] is False, "the guide must remain advertising ineligible")
    require(bool(rec) and rec["author"] == "Pratik Zanke", "manifest extractor must recognise the visible byline")
    require(bool(rec) and rec["authoritative_source_count"] == SOURCE_COUNT and rec["secondary_source_count"] == 0, "manifest extractor must count all eight sources")
    require(not re.search(r"<h[23][^>]*>\s*Sources?\b", html[:html.index('id="sources"')]), "no heading before the Sources section may read as Sources")
    require(not re.search(r"adsbygoogle|googlesyndication|ca-pub", html + js), "no advertising code on this guide")

    # Script contract
    require("document.documentElement.classList.add('js')" in js and js.rstrip().endswith("}());"), "js class set last")
    allowed = set(re.findall(r"'(scenario_complete|counterfactual_complete|knowledge_check_complete|card_export)'", js))
    require(allowed == {"scenario_complete", "counterfactual_complete", "knowledge_check_complete", "card_export"}, "telemetry events")
    require(not re.search(r"\b(fetch|XMLHttpRequest|sendBeacon)\b", js), "no network calls from the guide script")
    require(len(re.findall(r"gtag\('event'", js)) == 1, "single gtag call site")
    require(not re.search(r"\.(grade|score|value)\b[^;\n]*gtag|gtag[^;\n]*(score|grade)", js), "telemetry must not carry score or grade")
    require("localStorage.setItem" not in js and "sessionStorage" not in js, "no storage writes")

    if ISSUES:
        print(f"FAIL: {len(ISSUES)} issue(s)")
        for issue in ISSUES:
            print(f"  - {issue}")
        return 1
    print("OK: The Invisible Bank static contract holds")
    return 0


if __name__ == "__main__":
    sys.exit(main())
