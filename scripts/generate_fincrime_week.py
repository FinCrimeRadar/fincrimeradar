#!/usr/bin/env python3
"""
FinCrimeRadar FinCrime Week: validates every data/fincrime-week/*.json
weekly issue file and renders the static homepage section, the
fincrime-week.html archive page.

No model calls, search calls, RSS readers, or network fetches anywhere in
this script. Every text field is escaped via fincrime_week_lib.esc() before
rendering. Content is entirely manually curated: this script only
validates and renders what's already written under data/fincrime-week/.

Usage: python scripts/generate_fincrime_week.py
Exits non-zero, printing the file, item id, and failing field, on the
first validation failure.
"""

import ipaddress
import json
import re
import sys
import unicodedata
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fincrime_week_lib import DATA_DIR, esc, load_latest_published_fincrime_week

SITE = "https://fincrimeradar.org"
INDEX_HTML_PATH = Path(__file__).resolve().parent.parent / "index.html"
ARCHIVE_HTML_PATH = Path(__file__).resolve().parent.parent / "fincrime-week.html"

MARKER_START = "<!-- FINCRIME_WEEK_START -->"
MARKER_END = "<!-- FINCRIME_WEEK_END -->"

REQUIRED_TOP_LEVEL_FIELDS = ("week", "period_start", "period_end", "published_at", "author", "items")
REQUIRED_ITEM_FIELDS = (
    "id", "headline", "source_name", "source_url", "published_date",
    "jurisdiction", "category", "signal", "what_happened", "why_it_matters",
    "radar_implication", "primary_source", "reviewed",
)
STRING_ITEM_FIELDS = (
    "id", "headline", "source_name", "source_url", "jurisdiction",
    "category", "signal", "what_happened", "why_it_matters", "radar_implication",
)
NON_EMPTY_TEXT_FIELDS = ("what_happened", "why_it_matters", "radar_implication")

SIGNAL_VALUES = {"CRITICAL", "REGULATORY", "ENFORCEMENT", "EMERGING", "WATCH"}
CATEGORY_VALUES = {
    "AML_CTF", "SANCTIONS", "FRAUD", "CRYPTO", "CORRUPTION",
    "ASSET_RECOVERY", "FINANCIAL_CRIME",
}

WEEK_PATTERN = re.compile(r"^(\d{4})-W(\d{2})$")

SUPPORTING_SOURCE_KEYS = {"source_name", "source_url", "note"}


HOST_LABEL = re.compile(r"^(?!-)[A-Za-z0-9-]{1,63}(?<!-)$")
INVISIBLE_CATEGORIES = {"Cc", "Cf", "Zs", "Zl", "Zp"}
PORT_TAIL = re.compile(r"^:[1-9][0-9]{0,4}$")
BRACKETED_HOST = re.compile(r"^\[[^\]]+\](:[0-9]*)?$")
NUMERIC_LABEL = re.compile(r"^(?:[0-9]+|0[xX][0-9a-fA-F]*)$")


def _https_url_ok(url):
    """True only for an unambiguous absolute https URL. Rejects non-strings,
    whitespace and control characters, backslashes, embedded credentials,
    percent-encoding or other ambiguity in the authority, malformed or
    bracketed-but-invalid hosts, and invalid ports. Never raises: any
    parsing failure is a False. Query strings and fragments are allowed.
    Deliberately no domain allowlist."""
    if not isinstance(url, str) or not url or "\\" in url or re.search(r"[\s\x00-\x1f\x7f]", url):
        return False
    if any(unicodedata.category(ch) in INVISIBLE_CATEGORIES for ch in url):  # zero-width, bidi, soft hyphen, odd spaces
        return False
    try:
        parsed = urlsplit(url)
        host = parsed.hostname
        port = parsed.port  # raises ValueError for a non-numeric or out-of-range port
    except ValueError:
        return False
    if parsed.scheme != "https" or not host:
        return False
    netloc = parsed.netloc
    tail = netloc[netloc.rfind("]") + 1:] if "[" in netloc else (netloc[netloc.index(":"):] if ":" in netloc else "")
    if tail and not PORT_TAIL.match(tail):  # no empty, zero or zero-padded port
        return False
    if "@" in netloc or "%" in netloc or parsed.username is not None or parsed.password is not None:
        return False
    if "[" in netloc or ":" in host:  # IPv6 literal must be bracketed and valid, on any Python version
        if not BRACKETED_HOST.match(netloc):
            return False
        try:
            ipaddress.IPv6Address(host)
        except ValueError:
            return False
        return True
    try:
        host = host[:-1] if host.endswith(".") else host  # at most one trailing dot
        host = host.encode("idna").decode("ascii")  # accept Unicode hostnames
        host.encode("ascii").decode("idna")  # rejects malformed punycode such as xn--a
    except UnicodeError:
        return False
    if len(host) > 253:
        return False
    labels = host.split(".")
    if not all(HOST_LABEL.match(label) for label in labels):
        return False
    if NUMERIC_LABEL.match(labels[-1]):
        # Browsers parse a host whose last label is decimal or 0x-hex as an
        # IPv4 address (0x7f000001, 127.0.0.0x1, foo.127). Accept it only
        # when it is a plain dotted-decimal IPv4 address.
        try:
            ipaddress.IPv4Address(host)
        except ValueError:
            return False
    return True


def _url_key(url):
    """Normalised comparison key for duplicate detection: IDNA host in
    lowercase without one trailing dot, default HTTPS port 443 made
    explicit, upper-case percent escapes, no fragment, no trailing slash.
    urlsplit keeps the whole path, so distinct semicolon path parameters
    stay distinct. Only called on URLs that passed _https_url_ok."""
    p = urlsplit(url)
    host = p.hostname or ""
    host = host[:-1] if host.endswith(".") else host
    try:
        host = host.encode("idna").decode("ascii")
    except UnicodeError:
        pass
    def norm(text):
        def fix(m):
            ch = chr(int(m.group(1), 16))
            return ch if re.match(r"[A-Za-z0-9._~-]", ch) else m.group(0).upper()
        return re.sub(r"%([0-9a-fA-F]{2})", fix, text)
    path = p.path[:-1] if p.path.endswith("/") and p.path != "/" else p.path  # at most one trailing slash
    return (host, p.port or 443, norm(path), norm(p.query))


def _validate_supporting_sources(path, item_id, item):
    """supporting_sources is optional. When present it must be a list of
    objects with a non-empty source_name, an HTTPS source_url and an
    optional string note. No other keys, no repeated URL, and no entry may
    repeat the item's own source_url."""
    if "supporting_sources" not in item:
        return
    entries = item["supporting_sources"]
    if not isinstance(entries, list):
        raise ValidationError(path, item_id, "supporting_sources", "must be a list")
    seen = {_url_key(item["source_url"])}
    for n, entry in enumerate(entries, start=1):
        label = f"supporting_sources[{n}]"
        if not isinstance(entry, dict):
            raise ValidationError(path, item_id, label, "must be an object")
        unknown = set(entry) - SUPPORTING_SOURCE_KEYS
        if unknown:
            raise ValidationError(path, item_id, label, f"unknown keys: {sorted(unknown)}")
        name = entry.get("source_name")
        if not isinstance(name, str) or not name.strip():
            raise ValidationError(path, item_id, label, "source_name must be a non-empty string")
        url = entry.get("source_url")
        if not _https_url_ok(url):
            raise ValidationError(path, item_id, label, f"source_url must be an HTTPS URL with a hostname: {url!r}")
        if _url_key(url) in seen:
            raise ValidationError(path, item_id, label, f"duplicate URL (repeats the primary or another supporting source): {url!r}")
        seen.add(_url_key(url))
        if "note" in entry and not isinstance(entry["note"], str):
            raise ValidationError(path, item_id, label, "note must be a string when present, not null")


class ValidationError(Exception):
    """Carries the file, item id (None for a file-level check), and the
    failing field, so main() can print exactly what CLAUDE.md requires on
    a validation failure."""

    def __init__(self, path, item_id, field, message):
        self.path = path
        self.item_id = item_id
        self.field = field
        location = "<file-level>" if item_id is None else item_id
        super().__init__(f"{path}: item={location} field={field}: {message}")


def _iso_date(path, item_id, field, value):
    if not isinstance(value, str):
        raise ValidationError(path, item_id, field, f"not a string: {value!r}")
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise ValidationError(path, item_id, field, f"not a valid ISO date: {value!r}")


def validate_file(path):
    """Validates one weekly issue file. Every check is scoped to this file
    alone, never against the rest of the archive. Returns the parsed dict
    on success. Raises ValidationError (or ValueError for malformed JSON)
    on the first failure found."""
    path = Path(path)
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"{path}: malformed JSON: {e}") from e

    if not isinstance(data, dict):
        raise ValidationError(path, None, "<root>", "top level must be a JSON object")

    for field in REQUIRED_TOP_LEVEL_FIELDS:
        if field not in data or data[field] is None:
            raise ValidationError(path, None, field, "missing required top-level field")

    for field in ("week", "period_start", "period_end", "published_at", "author"):
        if not isinstance(data[field], str):
            raise ValidationError(path, None, field, f"must be a string: {data[field]!r}")

    items = data["items"]
    if not isinstance(items, list):
        raise ValidationError(path, None, "items", "must be a list")

    seen_ids = set()
    seen_urls = set()
    for position, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            raise ValidationError(path, f"items[{position}]", "item", "must be an object")
        item_id = item.get("id")

        for field in REQUIRED_ITEM_FIELDS:
            if field not in item or item[field] is None:
                raise ValidationError(path, item_id if isinstance(item_id, str) else f"items[{position}]", field, "missing required field")

        for field in STRING_ITEM_FIELDS:  # checked before any set membership: lists and dicts are unhashable
            if not isinstance(item[field], str):
                raise ValidationError(path, item_id if isinstance(item_id, str) else f"items[{position}]", field, f"must be a string: {item[field]!r}")

        if item_id in seen_ids:
            raise ValidationError(path, item_id, "id", "duplicate id within file")
        seen_ids.add(item_id)

        source_url = item["source_url"]
        if not _https_url_ok(source_url):
            raise ValidationError(path, item_id, "source_url", f"must be HTTPS with a hostname: {source_url!r}")
        if _url_key(source_url) in seen_urls:
            raise ValidationError(path, item_id, "source_url", "duplicate source_url within file")
        seen_urls.add(_url_key(source_url))

        _iso_date(path, item_id, "published_date", item["published_date"])

        if item["category"] not in CATEGORY_VALUES:
            raise ValidationError(path, item_id, "category", f"not a valid category: {item['category']!r}")
        if item["signal"] not in SIGNAL_VALUES:
            raise ValidationError(path, item_id, "signal", f"not a valid signal: {item['signal']!r}")

        for field in NON_EMPTY_TEXT_FIELDS:
            if not str(item[field]).strip():
                raise ValidationError(path, item_id, field, "must be non-empty")

        if not isinstance(item["primary_source"], bool):
            raise ValidationError(path, item_id, "primary_source", f"must be true or false: {item['primary_source']!r}")

        if item["reviewed"] is not True:
            raise ValidationError(path, item_id, "reviewed", "must be true before publication")

        _validate_supporting_sources(path, item_id, item)

    week_str = data["week"]
    m = WEEK_PATTERN.match(week_str)
    if not m:
        raise ValidationError(path, None, "week", f"not in YYYY-WNN format: {week_str!r}")
    iso_year, iso_week = int(m.group(1)), int(m.group(2))

    if path.stem != week_str:
        raise ValidationError(
            path, None, "week", f"filename {path.name!r} does not match week field {week_str!r}"
        )

    try:
        week_monday = date.fromisocalendar(iso_year, iso_week, 1)
        week_sunday = date.fromisocalendar(iso_year, iso_week, 7)
    except ValueError:
        raise ValidationError(path, None, "week", f"not a valid ISO calendar week: {week_str!r}")

    period_start = _iso_date(path, None, "period_start", data["period_start"])
    period_end = _iso_date(path, None, "period_end", data["period_end"])
    published_at = _iso_date(path, None, "published_at", data["published_at"])

    if not (week_monday <= period_start <= week_sunday):
        raise ValidationError(
            path, None, "period_start",
            f"{period_start.isoformat()} falls outside ISO week {week_str} "
            f"({week_monday.isoformat()} to {week_sunday.isoformat()})",
        )

    if period_end != period_start + timedelta(days=6):
        raise ValidationError(
            path, None, "period_end",
            f"{period_end.isoformat()} is not exactly six days after period_start {period_start.isoformat()}",
        )

    if published_at < period_end:
        raise ValidationError(
            path, None, "published_at",
            f"{published_at.isoformat()} is earlier than period_end {period_end.isoformat()}",
        )

    return data


def load_all_valid_issues(data_dir=None):
    """Validates every file under data_dir, fail-fast on the first
    failure. Returns a list of (path, data) tuples, filename order."""
    directory = Path(data_dir) if data_dir is not None else DATA_DIR
    return [(path, validate_file(path)) for path in sorted(directory.glob("*.json"))]


# ---------------- Homepage rendering ----------------

def _fmt_date(iso_str):
    return date.fromisoformat(iso_str).strftime("%d %b %Y")


def _category_label(category):
    return category.replace("_", " ")


def _week_label(week_str):
    return f"Week {int(week_str.split('-W')[1])}"


def _date_range_label(period_start, period_end):
    start = date.fromisoformat(period_start)
    end = date.fromisoformat(period_end)
    return f"{start.strftime('%d %b')} to {end.strftime('%d %b %Y')}"


def render_homepage_fragment(reference_date=None, data_dir=None):
    """Returns the HTML fragment for the homepage section, or an empty
    string when no eligible issue exists (or the eligible issue has no
    items), rendering nothing between the markers, no header, no
    placeholder."""
    issue = load_latest_published_fincrime_week(reference_date=reference_date, data_dir=data_dir)
    if not issue or not issue.get("items"):
        return ""

    items = issue["items"]
    lead = items[0]
    supporting = items[1:5]

    lead_html = f"""
      <a class="fcw-lead" href="/fincrime-week.html" data-hover>
        <span class="fcw-chip">{esc(lead["signal"])} &middot; {esc(_category_label(lead["category"]))}</span>
        <h3>{esc(lead["headline"])}</h3>
        <p>{esc(lead["why_it_matters"])}</p>
        <span class="fcw-src">{esc(lead["source_name"])} &middot; {esc(lead["jurisdiction"])}</span>
      </a>"""

    supporting_html = "".join(
        f"""
      <a class="fcw-item" href="/fincrime-week.html" data-hover>
        <span class="fcw-chip fcw-chip-sm">{esc(i["signal"])}</span>
        <span class="fcw-item-head">{esc(i["headline"])}</span>
        <span class="fcw-src">{esc(i["source_name"])}</span>
      </a>"""
        for i in supporting
    )

    return f"""
<section class="fcw-section" aria-label="FinCrime Week">
  <div class="fcw-head">
    <span class="fcw-eyebrow">FinCrime Week</span>
    <span class="fcw-period">{_fmt_date(issue["period_start"])} &ndash; {_fmt_date(issue["period_end"])}</span>
  </div>
  <div class="fcw-grid">
    {lead_html}
    <div class="fcw-supporting">{supporting_html}
    </div>
  </div>
  <div class="fcw-links">
    <a class="fcw-cta" href="/fincrime-week.html" data-hover>Read the full briefing &rarr;</a>
    <a class="fcw-archive-link" href="/fincrime-week.html#archive" data-hover>Archive</a>
  </div>
</section>"""


def inject_homepage_section(html_text, fragment):
    start = html_text.index(MARKER_START) + len(MARKER_START)
    end = html_text.index(MARKER_END)
    if start > end:
        raise ValueError("FINCRIME_WEEK markers are missing or out of order in index.html")
    return html_text[:start] + "\n" + fragment + "\n" + html_text[end:]


# ---------------- Archive page rendering ----------------

def render_supporting_sources(item):
    """Renders the optional supporting_sources list, or nothing when the
    field is absent or empty. Names, notes and URLs are all escaped."""
    entries = item.get("supporting_sources") or []
    if not entries:
        return ""
    rows = []
    for entry in entries:
        note = entry.get("note")
        note_html = f' <span class="fcw-supporting-note">{esc(note)}</span>' if note else ""
        rows.append(
            f'<li><a href="{esc(entry["source_url"])}" rel="noopener" target="_blank">'
            f'{esc(entry["source_name"])}</a>{note_html}</li>'
        )
    return (
        '\n      <div class="fcw-supporting">'
        '\n        <h4 class="fcw-supporting-title">Supporting sources</h4>'
        '\n        <ul class="fcw-supporting-list">'
        + "".join(f"\n          {row}" for row in rows)
        + "\n        </ul>\n      </div>"
    )


def render_item_full(item):
    primary_badge = (
        '<span class="fcw-primary-badge">Primary source</span>'
        if item.get("primary_source")
        else ""
    )
    return f"""
    <article class="fcw-story">
      <h3>{esc(item["headline"])}</h3>
      <p class="fcw-story-meta">
        {esc(item["signal"])} &middot; {esc(_category_label(item["category"]))} &middot; {esc(item["jurisdiction"])}
        &middot; <a href="{esc(item["source_url"])}" rel="noopener" target="_blank">{esc(item["source_name"])}</a>
        {primary_badge}
      </p>
      <div class="callout info">
        <div class="callout-icon">&#128220;</div>
        <div class="callout-body">
          <div class="callout-title">What happened</div>
          <div class="callout-text">{esc(item["what_happened"])}</div>
        </div>
      </div>
      <div class="callout warning">
        <div class="callout-icon">&#9888;</div>
        <div class="callout-body">
          <div class="callout-title">Why it matters</div>
          <div class="callout-text">{esc(item["why_it_matters"])}</div>
        </div>
      </div>
      <div class="callout new">
        <div class="callout-icon">&#128225;</div>
        <div class="callout-body">
          <div class="callout-title">Radar implication</div>
          <div class="callout-text">{esc(item["radar_implication"])}</div>
        </div>
      </div>{render_supporting_sources(item)}
    </article>"""


def render_issue_article(data, pager_html="", is_latest=False):
    """Only the latest issue renders visible. Every older issue renders
    with the native `hidden` attribute already in the static markup, so
    the browser never paints dozens of full issues before ARCHIVE_SCRIPT
    gets a chance to hide them; ARCHIVE_SCRIPT only ever needs to flip
    hidden on the (at most) two issues involved in a switch. The
    <noscript> override in render_archive_page keeps every issue
    readable when JavaScript is unavailable."""
    items_html = "".join(render_item_full(item) for item in data["items"])
    body_html = "\n".join(
        fragment.strip("\n")
        for fragment in (items_html, pager_html)
        if fragment.strip("\n")
    )
    hidden_attr = "" if is_latest else " hidden"
    return f"""
  <article class="fcw-issue" id="{esc(data["week"])}" data-week="{esc(data["week"])}"{hidden_attr}>
    <header class="fcw-issue-head">
      <h2>{_fmt_date(data["period_start"])} &ndash; {_fmt_date(data["period_end"])}</h2>
      <p class="fcw-byline">
        Written by {esc(data["author"])} &middot; Published {_fmt_date(data["published_at"])}
        &middot; <a href="/editorial-standards.html">Editorial standards</a>
      </p>
    </header>
{body_html}
  </article>"""


# ---------------- Archive navigator ----------------

def build_navigator_groups(issues_desc):
    """Groups (path, data) pairs, already sorted reverse-chronological by
    published_at, into (month_label, [data, ...]) tuples keyed by the
    calendar month and year of each issue's period_end (the week is
    grouped under the month it concludes in, not the month it starts in,
    so a week like 31 Aug-06 Sep groups under September). Purely
    data-driven from whatever files exist, scales to any number of
    issues with no hardcoded weeks."""
    groups = []
    current_key = None
    for _, data in issues_desc:
        end = date.fromisoformat(data["period_end"])
        key = (end.year, end.month)
        if key != current_key:
            groups.append((end.strftime("%B %Y"), []))
            current_key = key
        groups[-1][1].append(data)
    return groups


def render_navigator(issues_desc):
    if not issues_desc:
        return ""
    links_html = ""
    for label, items in build_navigator_groups(issues_desc):
        links_html += f'\n      <h2 class="fcw-nav-group">{esc(label)}</h2>'
        for d in items:
            links_html += f"""
      <a class="fcw-nav-link" href="#{esc(d["week"])}" data-week="{esc(d["week"])}">
        <span class="fcw-nav-week">{esc(_week_label(d["week"]))}</span>
        <span class="fcw-nav-range">{esc(_date_range_label(d["period_start"], d["period_end"]))}</span>
      </a>"""

    return f"""
  <nav class="fcw-nav" aria-label="Weekly issue navigator">
    <div class="fcw-nav-sticky">{links_html}
    </div>
  </nav>"""


def render_mobile_select(issues_desc):
    if not issues_desc:
        return ""
    options = "".join(
        f'<option value="{esc(d["week"])}">{esc(_week_label(d["week"]))} &middot; '
        f'{esc(_date_range_label(d["period_start"], d["period_end"]))}</option>'
        for _, d in issues_desc
    )
    return f"""
  <label class="fcw-visually-hidden" for="fcwMobileSelect">Select a week</label>
  <select class="fcw-mobile-select" id="fcwMobileSelect" aria-label="Select a week">{options}</select>"""


def render_issue_pager(issues_desc, index):
    """Previous week is the chronologically earlier issue (later in this
    reverse-chronological list); next week is the chronologically later
    one (earlier in the list). The latest issue has no next; the oldest
    has no previous."""
    prev_data = issues_desc[index + 1][1] if index + 1 < len(issues_desc) else None
    next_data = issues_desc[index - 1][1] if index > 0 else None

    def link(d, direction_class, text):
        return (
            f'<a class="fcw-pager-link {direction_class}" href="#{esc(d["week"])}" '
            f'data-week-link="{esc(d["week"])}">{text}</a>'
        )

    prev_html = (
        link(prev_data, "fcw-pager-prev", f'&larr; Previous week &middot; {esc(_week_label(prev_data["week"]))}')
        if prev_data
        else '<span class="fcw-pager-spacer"></span>'
    )
    next_html = (
        link(next_data, "fcw-pager-next", f'Next week &middot; {esc(_week_label(next_data["week"]))} &rarr;')
        if next_data
        else '<span class="fcw-pager-spacer"></span>'
    )

    return f"""
    <nav class="fcw-pager" aria-label="Adjacent weekly issues">
      {prev_html}
      {next_html}
    </nav>"""


PAGE_STYLE = """
  :root {
    --white:#ffffff; --off:#f7f8fa; --border:#e4e7ec;
    --muted:#6b7280; --text:#111827; --navy:#0f2044;
    --accent:#00c4a7; --accent-h:#00a892; --success:#16a34a;
  }
  * { box-sizing:border-box; }
  html { scroll-behavior:smooth; }
  body { margin:0; font-family:'Inter',system-ui,sans-serif; background:var(--off); color:var(--text); line-height:1.7; }

  nav { position:sticky; top:0; z-index:200; display:flex; align-items:center; justify-content:space-between; padding:0 2rem; height:72px; background:rgba(255,255,255,0.97); backdrop-filter:blur(8px); border-bottom:1px solid var(--border); }
  .nav-brand { display:flex; align-items:center; gap:8px; text-decoration:none; }
  .nav-links { display:flex; align-items:center; gap:1.25rem; }
  .nav-links a { font-size:13px; color:#374151; text-decoration:none; transition:color 0.15s; }
  .nav-links a:hover { color:var(--accent); }
  .nav-cta { padding:7px 16px; background:var(--accent); color:#fff !important; border-radius:6px; font-size:13px; font-weight:500; text-decoration:none; }
  .nav-cta:hover { background:var(--accent-h); color:#fff; }
  .nav-hamburger { display:none; background:none; border:none; font-size:22px; cursor:pointer; color:var(--navy); padding:4px 6px; line-height:1; }
  .mobile-nav { display:none; position:fixed; top:72px; left:0; right:0; background:#fff; border-bottom:1px solid var(--border); flex-direction:column; z-index:99; padding:0.5rem 0; box-shadow:0 8px 24px rgba(0,0,0,0.08); }
  .mobile-nav.open { display:flex; }
  .mobile-nav a { padding:14px 1.5rem; font-size:15px; color:#374151; text-decoration:none; font-weight:500; border-bottom:1px solid #f3f4f6; transition:background 0.1s; }
  .mobile-nav a:hover { background:#f9fafb; }
  .mobile-nav .mobile-nav-cta { margin:0.75rem 1.5rem 0.5rem; background:var(--accent); color:#fff !important; border-radius:8px; text-align:center; border-bottom:none; }
  @media(max-width:767px) {
    nav { padding:0 1rem; }
    .nav-hamburger { display:block; }
    .nav-links { display:none; }
    .nav-brand img { height:40px !important; width:auto !important; max-width:160px !important; }
  }

  .fcw-hero { max-width:900px; margin:0 auto; padding:3rem 1.5rem 1rem; }
  .fcw-hero .eyebrow { font-size:11px; font-weight:700; text-transform:uppercase; letter-spacing:1.2px; color:var(--accent); }
  .fcw-hero h1 { font-size:clamp(1.8rem,4vw,2.6rem); font-weight:700; color:var(--navy); margin:0.6rem 0 0.75rem; }
  .fcw-hero p { color:var(--muted); font-size:15px; max-width:640px; }

  .fcw-archive { max-width:1180px; margin:0 auto; padding:1rem 1.5rem 4rem; }
  .fcw-empty { color:var(--muted); font-size:15px; padding:2rem 0; }
  .fcw-archive-layout { display:grid; grid-template-columns:260px 1fr; gap:2.5rem; align-items:start; }
  .fcw-visually-hidden { position:absolute; width:1px; height:1px; padding:0; margin:-1px; overflow:hidden; clip:rect(0,0,0,0); white-space:nowrap; border:0; }

  /* Reset every property the bare nav{} rule above sets (that rule targets
     the site header, not this component): position/top/z-index carry the
     values this sidebar actually needs, the rest revert to normal so the
     sidebar doesn't inherit header chrome. See QUALITY_INCIDENTS.md #1. */
  .fcw-nav { position:sticky; top:88px; z-index:auto; display:block; align-items:normal; justify-content:normal; padding:0; height:auto; background:transparent; backdrop-filter:none; border-bottom:none; max-height:calc(100vh - 104px); overflow-y:auto; }
  .fcw-nav-group { font-size:11px; font-weight:700; text-transform:uppercase; letter-spacing:0.6px; color:var(--muted); margin:1.25rem 0 0.5rem; }
  .fcw-nav-group:first-child { margin-top:0; }
  .fcw-nav-link { display:block; padding:8px 10px; border-radius:8px; text-decoration:none; color:var(--text); border-left:3px solid transparent; margin-bottom:2px; }
  .fcw-nav-link:hover { background:var(--off); }
  .fcw-nav-link.active, .fcw-nav-link[aria-current="true"] { background:#eafaf6; border-left-color:var(--accent); }
  .fcw-nav-link:focus-visible { outline:2px solid var(--accent); outline-offset:2px; }
  .fcw-nav-week { display:block; font-size:13px; font-weight:600; color:var(--navy); }
  .fcw-nav-range { display:block; font-size:11.5px; color:var(--muted); margin-top:1px; }

  .fcw-mobile-select { display:none; }

  /* Same bare nav{} collision as .fcw-nav above: reset position/z-index/
     height/background/backdrop-filter/border-bottom explicitly. */
  .fcw-pager { position:static; top:auto; z-index:auto; height:auto; background:transparent; backdrop-filter:none; border-bottom:none; display:flex; justify-content:space-between; align-items:center; gap:1rem; margin-top:1.5rem; padding:1.25rem 0 0; border-top:1px solid var(--border); }
  .fcw-pager-link { font-size:13px; font-weight:600; color:var(--accent); text-decoration:none; }
  .fcw-pager-link:hover { text-decoration:underline; }
  .fcw-pager-link:focus-visible { outline:2px solid var(--accent); outline-offset:2px; }
  .fcw-pager-next { margin-left:auto; text-align:right; }

  @media(max-width:900px) {
    .fcw-archive-layout { grid-template-columns:1fr; }
    .fcw-nav { display:none; }
    .fcw-mobile-select { display:block; width:100%; padding:12px 14px; margin-bottom:1.25rem; border:1px solid var(--border); border-radius:10px; background:var(--white); color:var(--text); font-family:inherit; font-size:14px; }
    .fcw-mobile-select:focus-visible { outline:2px solid var(--accent); outline-offset:2px; }
  }

  .fcw-issue { border:1px solid var(--border); border-radius:14px; background:var(--white); padding:1.75rem 2rem; margin-bottom:1.5rem; }
  .fcw-issue-head h2 { font-size:20px; color:var(--navy); margin:0 0 6px; }
  .fcw-byline { font-size:12.5px; color:var(--muted); margin:0 0 1.25rem; }
  .fcw-byline a { color:var(--accent); text-decoration:none; }
  .fcw-byline a:hover { text-decoration:underline; }
  .fcw-story { padding-top:1rem; margin-top:1rem; border-top:1px solid var(--border); }
  .fcw-story:first-of-type { border-top:none; margin-top:0; }
  .fcw-story h3 { font-size:16px; color:var(--navy); margin:0 0 6px; }
  .fcw-story-meta { font-size:12px; color:var(--muted); margin:0 0 10px; text-transform:uppercase; letter-spacing:0.3px; }
  .fcw-story-meta a { color:var(--accent); text-decoration:none; }
  .fcw-story-meta a:hover { text-decoration:underline; }
  .fcw-supporting { margin-top:12px; font-size:13px; }
  .fcw-supporting-title { font-size:12px; margin:0 0 4px; color:var(--muted); text-transform:uppercase; letter-spacing:0.3px; }
  .fcw-supporting-list { margin:0; padding-left:1.2rem; }
  .fcw-supporting-list li { margin:2px 0; overflow-wrap:anywhere; }
  .fcw-supporting-list a { color:var(--accent); }
  .fcw-supporting-note { color:var(--muted); }
  .fcw-primary-badge { display:inline-block; margin-left:6px; padding:2px 7px; border-radius:4px; background:#dcfce7; color:#166534; font-size:10px; font-weight:700; letter-spacing:0.3px; text-transform:uppercase; }

  .callout { border-radius:10px; padding:1.1rem 1.4rem; margin:1rem 0; display:flex; gap:12px; }
  .callout-icon { font-size:18px; flex-shrink:0; margin-top:1px; }
  .callout-body { flex:1; }
  .callout-title { font-size:12px; font-weight:700; margin-bottom:4px; text-transform:uppercase; letter-spacing:0.4px; }
  .callout-text { font-size:13.5px; line-height:1.6; }
  .callout.info { background:#eff6ff; border:1px solid #bfdbfe; }
  .callout.info .callout-title { color:#1e40af; }
  .callout.info .callout-text { color:#1e3a8a; }
  .callout.warning { background:#fffbeb; border:1px solid #fde68a; }
  .callout.warning .callout-title { color:#92400e; }
  .callout.warning .callout-text { color:#78350f; }
  .callout.new { background:#f0fdf4; border:1px solid #86efac; border-left:3px solid var(--success); }
  .callout.new .callout-title { color:#166534; }
  .callout.new .callout-text { color:#14532d; }

  footer { background:var(--white); border-top:1px solid var(--border); padding:2rem; text-align:center; font-size:12px; color:var(--muted); margin-top:2rem; }
  footer a { color:var(--muted); text-decoration:none; margin:0 8px; }
  footer a:hover { color:var(--accent); }
"""

NAV_HTML = """<nav>
  <a class="nav-brand" href="/">
    <img src="/logo.png" alt="FinCrimeRadar" width="660" height="237" style="height:44px;width:auto;max-width:200px;object-fit:contain;object-position:left center;display:block;" />
  </a>
  <div class="nav-links">
    <a href="/knowledge.html">Knowledge Hub</a>
    <a href="/fincrime-week.html">FinCrime Week</a>
    <a href="/scenario-lab.html">Scenario Lab</a>
    <a href="/kyb-lab.html">KYB Lab</a>
    <a href="/screen.html" class="nav-cta">Try the tool &rarr;</a>
  </div>
  <button class="nav-hamburger" id="navHamburger" onclick="toggleMobileNav()" aria-label="Toggle menu">&#9776;</button>
</nav>
<div class="mobile-nav" id="mobileNav">
  <a href="/knowledge.html">Knowledge Hub</a>
  <a href="/fincrime-week.html">FinCrime Week</a>
  <a href="/scenario-lab.html">Scenario Lab</a>
  <a href="/kyb-lab.html">KYB Lab</a>
  <a href="/screen.html" class="mobile-nav-cta">Try the tool &rarr;</a>
</div>
<script>
  function toggleMobileNav(){
    document.getElementById('mobileNav').classList.toggle('open');
  }
</script>"""


ARCHIVE_SCRIPT = """
(function () {
  var issues = document.querySelectorAll('.fcw-issue');
  if (!issues.length) { return; }

  var navLinks = document.querySelectorAll('.fcw-nav-link');
  var select = document.getElementById('fcwMobileSelect');
  var defaultWeek = issues[0].id;

  function isKnownWeek(week) {
    return !!(week && document.getElementById(week));
  }

  function showWeek(week, updateHash) {
    if (!isKnownWeek(week)) { week = defaultWeek; }
    issues.forEach(function (el) { el.hidden = el.id !== week; });
    navLinks.forEach(function (a) {
      var active = a.getAttribute('data-week') === week;
      a.classList.toggle('active', active);
      if (active) { a.setAttribute('aria-current', 'true'); }
      else { a.removeAttribute('aria-current'); }
    });
    if (select) { select.value = week; }
    if (updateHash && history.replaceState) { history.replaceState(null, '', '#' + week); }
  }

  function currentHashWeek() {
    return (location.hash || '').replace('#', '');
  }

  navLinks.forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      showWeek(a.getAttribute('data-week'), true);
    });
  });

  document.querySelectorAll('[data-week-link]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      showWeek(a.getAttribute('data-week-link'), true);
    });
  });

  if (select) {
    select.addEventListener('change', function () { showWeek(select.value, true); });
  }

  window.addEventListener('hashchange', function () { showWeek(currentHashWeek(), false); });

  showWeek(currentHashWeek() || defaultWeek, false);
})();
"""


def render_archive_page(issues_desc):
    if issues_desc:
        nav_html = render_navigator(issues_desc)
        mobile_select_html = render_mobile_select(issues_desc)
        issues_html = "".join(
            render_issue_article(data, render_issue_pager(issues_desc, i), is_latest=(i == 0))
            for i, (_, data) in enumerate(issues_desc)
        )
        body = f"""
  <div class="fcw-archive-layout">
    {nav_html}
    <div class="fcw-main">
      {mobile_select_html}
      <div class="fcw-issues" id="fcwIssues">{issues_html}
      </div>
    </div>
  </div>"""
        script_tag = f"<script>{ARCHIVE_SCRIPT}</script>"
    else:
        body = '<p class="fcw-empty">No FinCrime Week issues published yet. Check back soon.</p>'
        script_tag = ""

    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<script src="/js/consent.js" data-analytics="off"></script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>FinCrime Week | FinCrimeRadar</title>
<meta name="description" content="FinCrime Week: a practitioner-curated weekly briefing on AML, sanctions, fraud and financial crime developments, with primary sources and radar implications for every story.">
<link rel="canonical" href="{SITE}/fincrime-week.html">
<meta name="robots" content="index, follow">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=DM+Serif+Display:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/brand.css">
<style>{PAGE_STYLE}</style>
<noscript>
<style>
.fcw-issue[hidden] {{
  display: block !important;
}}
</style>
</noscript>
</head>
<body>
{NAV_HTML}

<div class="fcw-hero">
  <span class="eyebrow">Manually curated, primary-sourced</span>
  <h1>FinCrime Week</h1>
  <p>Every published issue, in full, most recent first. Written and reviewed by a financial crime specialist and former Acting MLRO, sourced directly from regulators, courts and government publications.</p>
</div>

<div class="fcw-archive" id="archive">
{body}
</div>

<div id="site-footer"></div>
<script defer src="/js/site-chrome.js"></script>
{script_tag}
</body>
</html>"""


# ---------------- Main ----------------

def main():
    try:
        issues = load_all_valid_issues()
    except (ValidationError, ValueError) as e:
        sys.exit(f"ABORT: {e}")

    issues_desc = sorted(issues, key=lambda pair: pair[1]["published_at"], reverse=True)

    fragment = render_homepage_fragment()
    index_html = INDEX_HTML_PATH.read_text(encoding="utf-8")
    try:
        index_html = inject_homepage_section(index_html, fragment)
    except ValueError as e:
        sys.exit(f"ABORT: {e}")
    INDEX_HTML_PATH.write_text(index_html, encoding="utf-8")

    ARCHIVE_HTML_PATH.write_text(render_archive_page(issues_desc), encoding="utf-8")

    print(f"Validated {len(issues)} weekly issue file(s). Homepage and archive page written.")


if __name__ == "__main__":
    main()
