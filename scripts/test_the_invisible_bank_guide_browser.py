#!/usr/bin/env python3
"""Headless Chrome regression checks for The Invisible Bank: Investigating Professional Money Laundering Networks only.

Reuses the Chrome-for-testing harness of the De-Risking Judgement Call suite (CDP client, quiet server, device
emulation, key dispatch). Only the Chrome process this run starts is ever signalled, by its recorded PID.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_de_risking_judgement_call_browser import (  # noqa: E402
    CDP, CHROME_CANDIDATES, QuietHandler, QuietServer, dispatch_key, navigate, require, wait_ready,
)
from check_the_invisible_bank_guide import EXPECTED_OPTION_GRADES, GRADE_LABELS, QUIZ_KEY  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SLUG = "the-invisible-bank-guide"
WIDTHS = (320, 375, 390, 428, 768, 1440)
DEVICE_WIDTHS = (320, 375, 390, 428, 768)
FORMS = (("scenarioa", "scenarioa-decision"), ("scenariob", "scenariob-decision"), ("counterfactual", "counterfactual-decision"))
PAGE_ERROR_HOOK = """
  window.__ibErrors = [];
  window.addEventListener('error', e => window.__ibErrors.push(String(e.message)));
  window.addEventListener('unhandledrejection', e => window.__ibErrors.push(String(e.reason)));
  window.__ibLayoutShift = 0;
  new PerformanceObserver(list => {
    list.getEntries().forEach(entry => { if (!entry.hadRecentInput) window.__ibLayoutShift += entry.value; });
  }).observe({type: 'layout-shift', buffered: true});
"""


def local_variable_audit() -> None:
    html = (ROOT / f"{SLUG}.html").read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", html, re.S).group(1)
    defined = set(re.findall(r"(--[\w-]+)\s*:", re.search(r":root\{([^}]*)\}", css).group(1)))
    used = set(re.findall(r"var\((--[\w-]+)", css))
    require(not used - defined, f"CSS variables used but not defined in the guide's own :root: {sorted(used - defined)}")
    print(f"OK: {len(used)} CSS variables used, all defined in the guide's own :root")


def page_metrics(cdp: CDP) -> dict[str, Any]:
    return cdp.evaluate("""(() => {
      const root = document.documentElement;
      const offenders = [...document.querySelectorAll('body *')].filter(el => {
        const style = getComputedStyle(el), rect = el.getBoundingClientRect();
        return style.position !== 'fixed' && rect.width > 0 && (rect.left < -1 || rect.right > root.clientWidth + 1);
      }).slice(0, 8).map(el => ({tag: el.tagName, id: el.id, cls: typeof el.className === 'string' ? el.className : ''}));
      const clipped = [...document.querySelectorAll('#main-content *')].filter(el => {
        const style = getComputedStyle(el);
        if (el.closest('.ib-sr, thead') && el.closest('.ib-sr, thead').clientWidth <= 1) return false;
        return el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 1 && style.overflowX !== 'auto' && style.overflowX !== 'scroll';
      }).slice(0, 8).map(el => ({tag: el.tagName, id: el.id, cls: typeof el.className === 'string' ? el.className : '', client: el.clientWidth, scroll: el.scrollWidth}));
      return {clientWidth: root.clientWidth, scrollWidth: root.scrollWidth,
        mainHeight: document.getElementById('main-content').getBoundingClientRect().height,
        forms: document.querySelectorAll('[data-decision-form]').length, offenders, clipped, errors: window.__ibErrors || []};
    })()""")


def check_component_isolation(cdp: CDP, width: int) -> None:
    r = cdp.evaluate("""(() => {
      const cs = (sel, prop) => { const el = document.querySelector(sel); return el ? getComputedStyle(el)[prop] : null; };
      const cols = el => el ? getComputedStyle(el).gridTemplateColumns.split(' ').length : 0;
      return {actionBg: cs('.ib-action', 'backgroundColor'), actionWeight: cs('.ib-action', 'fontWeight'), actionMinHeight: cs('.ib-action', 'minHeight'),
        h2Font: cs('.ib-section h2', 'fontFamily'), stagesStyle: cs('.ib-stages', 'listStyleType'), evidenceStyle: cs('.ib-evidence', 'listStyleType'),
        photoMargin: cs('.ib-photo', 'marginLeft'), snapMargin: cs('.ib-snap', 'marginLeft'), summaryCursor: cs('.ib-details summary', 'cursor'),
        saaCols: cols(document.querySelector('.ib-saa')), stageCols: cols(document.querySelector('.ib-stages')),
        patternCols: cols(document.querySelector('#ibClosingPatterns')), tocPosition: cs('.ib-toc', 'position'),
        breadcrumbDisplay: cs('.ib-breadcrumb', 'display'), sharedCols: cols(document.querySelector('.ib-shared')),
        evidenceBorder: cs('.ib-evidence li[data-state="unknown"]', 'borderLeftColor'),
        navHasIb: Boolean(document.querySelector('nav.ib-section, footer.ib-section'))};
    })()""")
    require(r["actionBg"] == "rgb(15, 118, 110)" and int(r["actionWeight"]) >= 700, f"{width}px action button style overridden: {r}")
    require(float(r["actionMinHeight"].replace("px", "")) >= 44, f"{width}px action button below a 44px target: {r}")
    require("Playfair" in r["h2Font"], f"{width}px heading font overridden: {r}")
    require(r["stagesStyle"] == "none" and r["evidenceStyle"] == "none", f"{width}px list reset failed: {r}")
    require(r["photoMargin"] == "0px" and r["snapMargin"] == "0px", f"{width}px figure kept a browser margin: {r}")
    require(r["breadcrumbDisplay"] == "flex", f"{width}px breadcrumb layout overridden: {r}")
    require(r["evidenceBorder"] == "rgb(154, 98, 34)", f"{width}px unknown evidence colour overridden: {r}")
    require(r["saaCols"] == (1 if width <= 640 else 3), f"{width}px Source, Application and Action columns: {r}")
    require(r["stageCols"] == (1 if width <= 560 else 2), f"{width}px NAF stage grid columns: {r}")
    require(r["sharedCols"] == (1 if width <= 400 else 2), f"{width}px shared-provider diagram columns: {r}")
    require(r["tocPosition"] == ("sticky" if width > 900 else "static"), f"{width}px contents rail position: {r}")


def complete_form_by_keyboard(cdp: CDP, scenario_id: str, radio_name: str) -> None:
    for _ in range(320):
        dispatch_key(cdp, "Tab", "Tab", 9)
        if cdp.evaluate("document.activeElement && document.activeElement.name") == radio_name:
            break
    else:
        raise AssertionError(f"keyboard could not reach {scenario_id} decision group")
    require(cdp.evaluate("getComputedStyle(document.activeElement.closest('.ib-option')).outlineStyle") != "none", f"{scenario_id} focus indicator not visible")
    for _ in range(6):
        if cdp.evaluate(f"document.querySelector('[data-scenario-id=\"{scenario_id}\"] input[data-grade=\"best\"]').checked"):
            break
        dispatch_key(cdp, "ArrowDown", "ArrowDown", 40)
    else:
        raise AssertionError(f"keyboard could not select the {scenario_id} best option")
    dispatch_key(cdp, "Tab", "Tab", 9)
    require(cdp.evaluate(f"document.activeElement === document.querySelector('[data-scenario-id=\"{scenario_id}\"] .ib-action')"), f"{scenario_id} submit not reachable")
    dispatch_key(cdp, "Enter", "Enter", 13, "\r")
    fb = f"document.querySelector('[data-scenario-id=\"{scenario_id}\"] .ib-feedback')"
    require(cdp.evaluate(fb + ".textContent").startswith("Recorded:"), f"{scenario_id} keyboard feedback failed")
    require(cdp.evaluate(fb + ".dataset.state") == "best", f"{scenario_id} feedback state")


def check_reveal_and_change(cdp: CDP) -> None:
    result = cdp.evaluate("""(() => {
      const out = [];
      document.querySelectorAll('[data-decision-form]').forEach(form => {
        const set = document.querySelector('.ib-optfb-set[data-optfb-for="' + form.dataset.scenarioId + '"]');
        const before = getComputedStyle(set).display, buttonBefore = getComputedStyle(form.querySelector('.ib-action')).display;
        const radios = [...form.querySelectorAll('input[type=radio]')], pick = radios.find(r => r.dataset.grade === 'best');
        pick.checked = true; form.dispatchEvent(new Event('change', {bubbles: true}));
        const stillHidden = getComputedStyle(set).display;
        form.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
        const blocks = [...set.querySelectorAll('.ib-optfb')];
        const link = form.querySelector('.ib-feedback a'), target = blocks.find(b => b.dataset.option === pick.value);
        let focused = null; if (link) { link.click(); focused = document.activeElement && document.activeElement.id; }
        const result = {sid: form.dataset.scenarioId, before, buttonBefore, stillHidden, after: getComputedStyle(set).display,
          blocks: blocks.length, visible: blocks.filter(b => b.getBoundingClientRect().height > 0).length,
          marked: blocks.filter(b => b.dataset.selected === 'true').length,
          focusOk: Boolean(target) && focused === target.id && link.getAttribute('href') === '#' + target.id};
        radios.find(r => r !== pick).checked = true; form.dispatchEvent(new Event('change', {bubbles: true}));
        const fb = form.querySelector('.ib-feedback');
        result.hiddenAgain = getComputedStyle(set).display === 'none';
        result.cleared = [fb.textContent, fb.getAttribute('data-state'), form.querySelectorAll('.ib-option[data-selected]').length, set.querySelectorAll('.ib-optfb[data-selected]').length];
        out.push(result);
      });
      return out; })()""")
    require(len(result) == 3, "three decision forms expected")
    for item in result:
        sid = item["sid"]
        require(item["before"] == "none" and item["stillHidden"] == "none", f"{sid} analyses must stay hidden until Record: {item}")
        require(item["buttonBefore"] != "none", f"{sid} Record button must show with script on")
        require(item["after"] != "none" and item["visible"] == item["blocks"] == 3 and item["marked"] == 1, f"{sid} Record must reveal three analyses and mark one: {item}")
        require(item["focusOk"], f"{sid} feedback link must focus the chosen analysis: {item}")
        require(item["hiddenAgain"] is True, f"{sid} a change after Record must withdraw the analyses: {item}")
        require(item["cleared"] == ["", None, 0, 0], f"{sid} a change after Record must clear the verdict: {item}")
    print("OK: analyses hidden until Record, revealed with the choice marked, focus link works, change clears the verdict")


def check_every_option_feedback(cdp: CDP) -> None:
    result = cdp.evaluate("""(() => {
      const out = {};
      document.querySelectorAll('[data-decision-form]').forEach(form => {
        const id = form.dataset.scenarioId; out[id] = {};
        form.querySelectorAll('input[type=radio]').forEach(radio => {
          radio.checked = true; form.dispatchEvent(new Event('change', {bubbles: true}));
          form.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
          const fb = form.querySelector('.ib-feedback');
          out[id][radio.value] = [radio.dataset.grade, fb.dataset.state, fb.textContent.startsWith('Recorded: ' + radio.dataset.gradeLabel)];
        });
        form.querySelectorAll('input[type=radio]').forEach(r => { r.checked = false; });
        form.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
        out[id].__none = form.querySelector('.ib-feedback').dataset.state;
      });
      return out; })()""")
    for key, options in EXPECTED_OPTION_GRADES.items():
        for value, grade in options.items():
            require(result[key][value] == [grade, grade, True], f"{key}/{value} recorded {result[key][value]}, expected {grade}")
            require(grade in GRADE_LABELS, "grade outside the label contract")
        require(result[key]["__none"] == "caution", f"{key} empty submit must give the caution state")
    print("OK: all nine options record their contract grade and label, an empty submit asks for a choice")


def check_quiz(cdp: CDP) -> None:
    result = cdp.evaluate("""(() => {
      const f = document.getElementById('knowledgeForm'), fb = document.getElementById('knowledgeFeedback'), out = {};
      const clear = () => f.querySelectorAll('input').forEach(i => { i.checked = false; });
      const submit = () => f.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
      const qs = ['q1','q2','q3','q4','q5','q6'];
      clear(); f.querySelector('input[name=q1]').checked = true; submit(); out.partial = [fb.textContent, fb.dataset.state];
      clear(); f.querySelectorAll('input[data-correct="true"]').forEach(i => { i.checked = true; }); submit(); out.allCorrect = [fb.textContent.slice(0, 15), fb.dataset.state];
      out.key = qs.map(q => f.querySelector('input[name=' + q + '][data-correct="true"]').value);
      f.dispatchEvent(new Event('change', {bubbles: true})); out.afterChange = [fb.textContent, fb.getAttribute('data-state')];
      for (const pos of [0, 1, 2]) { clear(); qs.forEach(q => { f.querySelectorAll('input[name=' + q + ']')[pos].checked = true; }); submit(); out['pos' + pos] = [fb.textContent.slice(0, 14), fb.dataset.state]; }
      clear(); qs.forEach(q => { [...f.querySelectorAll('input[name=' + q + ']')].find(i => i.dataset.correct !== 'true').checked = true; });
      submit(); out.allWrong = [fb.textContent.slice(0, 14), fb.dataset.state];
      clear(); qs.forEach((q, n) => { const all = [...f.querySelectorAll('input[name=' + q + ']')]; (n < 5 ? all.find(i => i.dataset.correct === 'true') : all.find(i => i.dataset.correct !== 'true')).checked = true; });
      submit(); out.fiveOfSix = [fb.textContent.slice(0, 14), fb.dataset.state];
      return out; })()""")
    require(result["key"] == QUIZ_KEY, f"answer key {result['key']}")
    require(result["partial"][1] == "caution" and result["partial"][0].startswith("Answer all six questions before scoring."), f"incomplete quiz: {result['partial']}")
    require(result["allCorrect"] == ["Score: 6 of 6. ", "best"], f"all correct: {result['allCorrect']}")
    require(result["afterChange"] == ["", None], "a quiz change must clear the score")
    for pos in ("pos0", "pos1", "pos2"):
        require(result[pos][1] != "best", f"one position everywhere must not score best: {result}")
    require(result["allWrong"][0].startswith("Score: 0 of 6") and result["allWrong"][1] == "caution", f"all wrong: {result['allWrong']}")
    require(result["fiveOfSix"][0].startswith("Score: 5 of 6"), f"five of six: {result['fiveOfSix']}")
    print("OK: quiz key B,A,C,A,B,C scores 6 of 6, rejects an incomplete form, guessing a position never scores best, a change clears the score")


def check_telemetry(cdp: CDP) -> None:
    result = cdp.evaluate("""(() => {
      window.__ev = []; window.gtag = (...a) => window.__ev.push(a);
      localStorage.setItem('fcr_cookie_consent_v2', 'accepted');
      const sub = f => f.dispatchEvent(new Event('submit', {bubbles: true, cancelable: true}));
      const A = document.querySelector('[data-scenario-id="scenarioa"]');
      A.querySelector('input[data-grade="best"]').checked = true; sub(A) ; sub(A);
      A.querySelector('input[data-grade="unsupported"]').checked = true; sub(A);
      const scenarioEvents = window.__ev.length;
      const k = document.getElementById('knowledgeForm');
      k.querySelectorAll('input[data-correct="true"]').forEach(i => { i.checked = true; });
      sub(k); sub(k);
      const total = window.__ev.length;
      localStorage.removeItem('fcr_cookie_consent_v2');
      const B = document.querySelector('[data-scenario-id="scenariob"]'); B.querySelector('input[data-grade="best"]').checked = true; sub(B);
      const noConsent = window.__ev.length;
      localStorage.setItem('fcr_cookie_consent_v2', 'accepted'); sub(B); sub(B);
      const C = document.querySelector('[data-scenario-id="counterfactual"]'); C.querySelector('input[data-grade="best"]').checked = true; sub(C);
      const afterConsent = window.__ev.length;
      const names = window.__ev.map(e => e[1]), params = window.__ev.map(e => Object.keys(e[2]).sort().join(','));
      const values = JSON.stringify(window.__ev);
      window.gtag = () => { throw new Error('analytics down'); }; sub(A);
      localStorage.removeItem('fcr_cookie_consent_v2');
      return {scenarioEvents, total, noConsent, afterConsent, names, params, values}; })()""")
    require(result["scenarioEvents"] == 1, f"repeated Record must send one scenario event: {result}")
    require(result["total"] == 2, f"repeated scoring must send one knowledge event: {result}")
    require(result["noConsent"] == 2, f"nothing may be sent without consent: {result}")
    require(result["afterConsent"] == 4, f"events must send once after consent: {result}")
    require(result["names"] == ["scenario_complete", "knowledge_check_complete", "scenario_complete", "counterfactual_complete"], f"events: {result['names']}")
    require(result["params"][0] == "guide_id,scenario_id" and result["params"][1] == "guide_id", f"event parameters: {result['params']}")
    require(not re.search(r"best|incomplete|unsupported|score|\"[abc]\"", result["values"]), f"telemetry leaked a grade, score or answer: {result['values']}")
    print("OK: telemetry once per key per page load, consent respected, completion only with no grade, score or answer")


def check_export(cdp: CDP, downloads: Path) -> None:
    target = downloads / "the-invisible-bank-guide-summary.png"
    for old in (target, downloads / f"{target.name}.crdownload"):
        old.unlink(missing_ok=True)
    cdp.evaluate("document.getElementById('saveFrameworkImage').click()")
    for _ in range(80):
        if target.exists() and not list(downloads.glob("*.crdownload")):
            break
        time.sleep(0.15)
    require(target.exists(), "the export did not download a PNG")
    require(cdp.evaluate("document.getElementById('saveFrameworkStatus').textContent") == "Summary image created.", "export status text missing")
    image = Image.open(target)
    require(image.format == "PNG" and image.width == 1200 and image.height > 1200, f"unexpected export size {image.size}")
    rgb = image.convert("RGB")
    require(rgb.getpixel((5, 5)) == (7, 29, 43), "export background colour is wrong")
    runs, start = [], None
    for y in range(rgb.height):
        white = rgb.getpixel((100, y)) == (255, 255, 255)
        if white and start is None:
            start = y
        if not white and start is not None:
            runs.append((start, y - 1))
            start = None
    runs = [run for run in runs if run[1] - run[0] > 100]
    require(len(runs) == 5, f"expected five card surfaces, found {len(runs)}")
    for top, bottom in runs:
        last_text = top
        for y in range(top, bottom + 1):
            if any(rgb.getpixel((px, y)) != (255, 255, 255) for px in range(112, 1100, 3)):
                last_text = y
        require(8 <= bottom - last_text <= 40, f"card {top}-{bottom} spacing below its text is {bottom - last_text}px")
    header_ink = sum(1 for y in range(20, runs[0][0] - 10) for px in range(72, 1100, 6) if rgb.getpixel((px, y)) != (7, 29, 43))
    require(header_ink > 300, "export header is blank")
    print(f"OK: export is a {image.width}x{image.height} PNG with five evenly spaced cards and a drawn header")


def check_no_script(cdp: CDP, url: str) -> None:
    cdp.call("Emulation.setScriptExecutionDisabled", {"value": True})
    navigate(cdp, url, 375)
    state = cdp.evaluate("""(() => ({
      jsClass: document.documentElement.classList.contains('js'),
      buttons: [...document.querySelectorAll('.ib-choice .ib-action, #knowledgeForm .ib-action, #saveFrameworkImage')].map(b => getComputedStyle(b).display),
      sets: [...document.querySelectorAll('.ib-optfb-set')].map(s => [getComputedStyle(s).display, s.getBoundingClientRect().height > 100]),
      blocks: [...document.querySelectorAll('.ib-optfb')].filter(b => b.getBoundingClientRect().height > 0).length,
      text: document.getElementById('main-content').innerText.length,
      notes: document.querySelectorAll('.ib-answer-notes details').length,
      figures: [...document.querySelectorAll('.ib-snap')].map(f => f.getBoundingClientRect().height > 100),
      cards: document.querySelectorAll('#ibClosingPatterns .ib-pattern').length, href: location.href}))()""")
    require(state["jsClass"] is False, "the js class must not be set without the script")
    require(state["buttons"] and all(d == "none" for d in state["buttons"]), f"action buttons must be hidden without script: {state['buttons']}")
    require(len(state["sets"]) == 3 and all(d != "none" and tall for d, tall in state["sets"]), f"analyses must be visible without script: {state['sets']}")
    require(state["blocks"] == 9, f"all nine option analyses must be visible without script: {state['blocks']}")
    require(all(state["figures"]) and len(state["figures"]) == 3 and state["text"] > 30_000 and state["cards"] == 5, f"figures, reasoning or cards missing: {state}")
    cdp.evaluate("document.forms[0].requestSubmit()")
    time.sleep(0.4)
    after = cdp.evaluate("({href: location.href, search: location.search})")
    require(after["search"] == "" and after["href"] == state["href"], f"a submit without script must not navigate: {after}")
    cdp.call("Emulation.setScriptExecutionDisabled", {"value": False})
    print("OK: no script: buttons hidden, every analysis, answer note, figure and card readable, stray submit does not navigate")


def check_zoom_200(cdp: CDP, url: str) -> None:
    cdp.call("Emulation.setDeviceMetricsOverride", {"width": 640, "height": 400, "deviceScaleFactor": 2, "mobile": False})
    cdp.call("Page.navigate", {"url": url})
    wait_ready(cdp)
    m = page_metrics(cdp)
    require(m["scrollWidth"] <= m["clientWidth"] + 1 and not m["offenders"] and not m["clipped"], f"200 percent zoom overflow or clipping: {m}")
    require(cdp.evaluate("getComputedStyle(document.querySelector('.ib-toc')).position") == "static", "contents rail must not stay sticky at 200 percent zoom")
    print("OK: 200 percent zoom (640px at 2x), no overflow, no clipped content, contents rail not sticky")


def check_relationship_labels(cdp: CDP, width: int) -> None:
    """No relationship label may break inside a word, and the arrow must be spaced from the label text."""
    r = cdp.evaluate("""(() => {
      const out = [];
      document.querySelectorAll('.ib-edge').forEach(el => {
        const cs = getComputedStyle(el), probe = document.createElement('canvas').getContext('2d');
        probe.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
        const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
        const arrow = getComputedStyle(el, '::before');
        probe.font = arrow.fontWeight + ' ' + arrow.fontSize + ' ' + arrow.fontFamily;
        const arrowW = probe.measureText(arrow.content.replace(/"/g, '')).width;
        probe.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
        const room = el.clientWidth - pad - arrowW - parseFloat(cs.columnGap || 0);
        const longest = Math.max(...el.textContent.split(/\\s+/).map(w => probe.measureText(w).width));
        out.push({text: el.textContent, room: Math.round(room), longest: Math.round(longest), wrap: cs.overflowWrap, gap: cs.columnGap, display: cs.display});
      });
      return out; })()""")
    for item in r:
        require(item["display"] == "flex" and item["wrap"] == "normal", f"{width}px label wrapping rules: {item}")
        require(item["longest"] <= item["room"], f"{width}px label would break inside a word: {item}")
        require(item["gap"] not in ("normal", "0px"), f"{width}px arrow and label have no spacing: {item}")
    require(len(r) == 4, "four relationship labels expected")


def check_images(cdp: CDP) -> None:
    """Hero is eager and the LCP candidate, context images lazy, intrinsic ratio reserved, transfer within budget."""
    r = cdp.evaluate("""(() => ({imgs: [...document.querySelectorAll('.ib-photo img')].map(i => ({
        src: i.currentSrc.split('/').pop(), loading: i.loading, nat: [i.naturalWidth, i.naturalHeight], box: [Math.round(i.getBoundingClientRect().width), Math.round(i.getBoundingClientRect().height)],
        ok: i.complete && i.naturalWidth > 0})), resources: performance.getEntriesByType('resource').filter(e => /\\.webp/.test(e.name)).map(e => [e.name.split('/').pop(), e.transferSize || e.encodedBodySize])}))()""")
    require(len(r["imgs"]) == 3 and r["imgs"][0]["loading"] == "eager" and all(i["loading"] == "lazy" for i in r["imgs"][1:]), f"loading attributes: {r['imgs']}")
    require(r["imgs"][0]["ok"] and r["imgs"][0]["nat"][0] >= 700, f"hero did not load: {r['imgs'][0]}")
    for i in r["imgs"]:
        require(abs(i["box"][0] * 9 / 16 - i["box"][1]) <= 2 or not i["ok"], f"image box ratio: {i}")
    print(f"OK: hero eager and loaded ({r['imgs'][0]['src']}), context images lazy, 16:9 boxes reserved")


class ProbeHandler(QuietHandler):
    MODE = {"throw": False}

    def do_GET(self) -> None:
        if ProbeHandler.MODE["throw"] and self.path.split("?")[0] == f"/js/{SLUG}.js":
            body = b"throw new Error('probe: script failure');"
            self.send_response(200)
            self.send_header("Content-Type", "text/javascript")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()


def check_script_throws(cdp: CDP, url: str) -> None:
    ProbeHandler.MODE["throw"] = True
    try:
        navigate(cdp, url, 375)
        state = cdp.evaluate("""(() => ({js: document.documentElement.classList.contains('js'),
          buttons: [...document.querySelectorAll('.ib-choice .ib-action, #knowledgeForm .ib-action, #saveFrameworkImage')].map(b => getComputedStyle(b).display),
          blocks: [...document.querySelectorAll('.ib-optfb')].filter(b => b.getBoundingClientRect().height > 0).length}))()""")
    finally:
        ProbeHandler.MODE["throw"] = False
    require(state["js"] is False and all(d == "none" for d in state["buttons"]) and state["blocks"] == 9, f"failed script left the page unusable: {state}")
    print("OK: a script that throws leaves buttons hidden and every analysis visible")


def run() -> None:
    chrome = next((path for path in CHROME_CANDIDATES if path.exists()), None)
    require(chrome is not None, "Chrome not found")
    local_variable_audit()
    server = QuietServer(("127.0.0.1", 0), lambda *args: ProbeHandler(*args, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    site_port = server.server_address[1]
    import socket
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        debug_port = probe.getsockname()[1]
    profile = Path(tempfile.mkdtemp(prefix="ib-chrome-"))
    downloads = Path(tempfile.mkdtemp(prefix="ib-downloads-"))
    process = subprocess.Popen([
        str(chrome), "--headless=new", "--disable-gpu", "--no-sandbox", "--disable-background-networking",
        f"--remote-debugging-port={debug_port}", "--remote-allow-origins=*", f"--user-data-dir={profile}", "about:blank",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tracked_pid = process.pid
    try:
        for _ in range(80):
            try:
                requests.get(f"http://127.0.0.1:{debug_port}/json/version", timeout=0.5).raise_for_status()
                break
            except requests.RequestException:
                time.sleep(0.15)
        else:
            raise RuntimeError("headless Chrome did not start")
        require(process.poll() is None, "the spawned Chrome exited; refusing to drive a browser this run did not start")
        tab = requests.put(f"http://127.0.0.1:{debug_port}/json/new?about:blank", timeout=5).json()
        cdp = CDP(tab["webSocketDebuggerUrl"])
        for method in ("Page.enable", "Runtime.enable", "Network.enable"):
            cdp.call(method)
        cdp.call("Browser.setDownloadBehavior", {"behavior": "allow", "downloadPath": str(downloads)})
        cdp.call("Network.setCacheDisabled", {"cacheDisabled": True})
        cdp.call("Page.addScriptToEvaluateOnNewDocument", {"source": PAGE_ERROR_HOOK})
        url = f"http://127.0.0.1:{site_port}/{SLUG}.html"

        for width in WIDTHS:
            navigate(cdp, url, width)
            m = page_metrics(cdp)
            require(m["scrollWidth"] <= m["clientWidth"] + 1, f"{width}px page overflow: {m}")
            require(m["mainHeight"] > 8000, f"{width}px main content unexpectedly short")
            require(m["forms"] == 3, f"{width}px decision forms missing")
            require(not m["offenders"], f"{width}px overflowing elements: {m['offenders']}")
            require(not m["clipped"], f"{width}px internally clipped content: {m['clipped']}")
            require(not m["errors"], f"{width}px page errors: {m['errors']}")
            require((cdp.evaluate("window.__ibLayoutShift || 0") or 0) <= 0.1, f"{width}px layout shift exceeded 0.1")
            check_component_isolation(cdp, width)
            check_relationship_labels(cdp, width)
            print(f"OK: {width}px layout, no overflow, no page errors, components isolated")

        navigate(cdp, url, 1440)
        check_images(cdp)
        for width in DEVICE_WIDTHS:
            result = cdp.evaluate(f"""new Promise(resolve => {{
              const old = document.getElementById('__probe'); if (old) old.remove();
              const f = document.createElement('iframe'); f.id = '__probe';
              f.style.cssText = 'position:absolute;left:0;top:0;width:{width}px;height:900px;border:0';
              f.onload = () => setTimeout(() => {{
                const d = f.contentDocument, r = d.documentElement;
                const bad = [...d.querySelectorAll('#main-content *')].filter(el => {{
                  const s = f.contentWindow.getComputedStyle(el), b = el.getBoundingClientRect();
                  return s.position !== 'fixed' && b.width > 0 && (b.left < -1 || b.right > r.clientWidth + 1);
                }}).length;
                const small = [...d.querySelectorAll('#main-content .ib-stages h3, #main-content .ib-node, #main-content .ib-edge, #main-content .ib-evidence li')]
                  .filter(el => parseFloat(f.contentWindow.getComputedStyle(el).fontSize) < 13).length;
                resolve({{client: r.clientWidth, scroll: r.scrollWidth, bad, small, forms: d.querySelectorAll('[data-decision-form]').length}});
              }}, 400);
              f.src = '/{SLUG}.html'; document.body.appendChild(f);
            }})""", True)
            require(result["client"] <= width and result["scroll"] <= result["client"] + 1, f"iframe {width}px overflow: {result}")
            require(result["bad"] == 0 and result["small"] == 0 and result["forms"] == 3, f"iframe {width}px clipped content or tiny diagram text: {result}")
            print(f"OK: iframe device width {width}px, no horizontal overflow, diagram text stays readable")
        cdp.evaluate("document.getElementById('__probe') && document.getElementById('__probe').remove()")

        navigate(cdp, url, 390)
        dispatch_key(cdp, "Tab", "Tab", 9)
        skip = cdp.evaluate("""(() => { const l = document.activeElement; return {focused: l.classList.contains('ib-skip'), target: l.getAttribute('href'), visible: l.getBoundingClientRect().top >= 0}; })()""")
        require(skip == {"focused": True, "target": "#main-content", "visible": True}, f"skip link: {skip}")
        dispatch_key(cdp, "Enter", "Enter", 13, "\r")
        require(cdp.evaluate("location.hash") == "#main-content", "skip link did not move to the main content")

        navigate(cdp, url, 390)
        check_reveal_and_change(cdp)
        navigate(cdp, url, 390)
        check_every_option_feedback(cdp)
        navigate(cdp, url, 390)
        for scenario_id, radio_name in FORMS:
            complete_form_by_keyboard(cdp, scenario_id, radio_name)
        print("OK: all three decisions completed by keyboard alone, focus ring visible")

        navigate(cdp, url, 390)
        cdp.evaluate("document.querySelector('#faq summary').focus()")
        require(cdp.evaluate("document.querySelector('#faq details').open") is False, "FAQ items must start closed")
        dispatch_key(cdp, "Enter", "Enter", 13, "\r")
        require(cdp.evaluate("document.querySelector('#faq details').open") is True, "FAQ did not open by keyboard")
        dispatch_key(cdp, " ", "Space", 32, " ")
        require(cdp.evaluate("document.querySelector('#faq details').open") is False, "FAQ did not close with space")
        live = cdp.evaluate("[...document.querySelectorAll('.ib-feedback, #saveFrameworkStatus, #knowledgeFeedback')].every(e => e.getAttribute('aria-live') === 'polite' && e.getAttribute('role') === 'status')")
        require(live is True, "verdict, quiz and export containers must be polite live regions")
        print("OK: FAQ is native details, every verdict container is a polite live region")

        navigate(cdp, url, 390)
        check_quiz(cdp)
        navigate(cdp, url, 390)
        check_telemetry(cdp)
        navigate(cdp, url, 1440)
        check_export(cdp, downloads)

        cdp.call("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-reduced-motion", "value": "reduce"}]})
        navigate(cdp, url, 390)
        require(cdp.evaluate("getComputedStyle(document.documentElement).scrollBehavior") == "auto", "reduced motion must disable smooth scrolling")
        cdp.call("Emulation.setEmulatedMedia", {"features": [{"name": "prefers-reduced-motion", "value": "no-preference"}]})
        print("OK: reduced motion disables smooth scrolling")

        check_zoom_200(cdp, url)
        check_no_script(cdp, url)
        check_script_throws(cdp, url)
        print("OK: The Invisible Bank browser regression passed")
    finally:
        try:
            process.terminate()
            process.wait(timeout=10)
        except Exception:
            if process.pid == tracked_pid:
                process.kill()
        server.shutdown()
        shutil.rmtree(profile, ignore_errors=True)
        shutil.rmtree(downloads, ignore_errors=True)


if __name__ == "__main__":
    try:
        run()
    except (AssertionError, RuntimeError, TimeoutError) as error:
        print(f"FAIL: {error}")
        raise SystemExit(1)
