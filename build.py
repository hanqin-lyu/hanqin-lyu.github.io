#!/usr/bin/env python3
"""Fill the generated parts of every page from data/*.json.

Pages stay plain, hand-written HTML. Only the regions between marker comments are
generated, for example:

    <!-- build:nav -->  ...replaced on every run...  <!-- /build:nav -->

Usage:
    python3 build.py           rewrite the pages
    python3 build.py --check   change nothing; exit 1 if any page is out of date

Adding a lab: add one entry to data/labs.json, add its page under Labs/, run this script.
Its commands go in data/tools.json; each Used-in link needs id="use-<tool>-<row>" at that
step of the write-up, and the build stops if one is missing.
It also stamps links to style.css, site.js and the other local CSS/JS files with ?v=<content hash>,
so run it after editing any of them too.
Standard library only; no build step on GitHub Pages - the generated HTML is committed.
"""
import datetime
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
RESUME = "Hanqin_Lyu_Cloud_Security_Engineer_Resume.pdf"
CONTACT = "mailto:hello@hanqinlyu.com"
HOME_LABS = 3  # how many labs "Latest write-ups" shows on the home page

MARKER = re.compile(r"(<!-- build:([a-z0-9-]+) -->)(.*?)(<!-- /build:\2 -->)", re.S)

# Cache busting: every link to a local stylesheet or script gets ?v=<first 8 hex of its SHA-256>.
# GitHub Pages lets browsers keep CSS and JS for 10 minutes; a new version string makes them
# fetch the new file at once, so a deploy never shows new HTML with old styles.
ASSETS = ["style.css", "briefing.css", "theme.js", "site.js", "toc.js", "briefing.js"]
ASSET_LINK = re.compile(r'((?:href|src)="(?:\.\./)*)(' + "|".join(re.escape(a) for a in ASSETS) + r')(?:\?v=[0-9a-f]+)?"')


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


PROJECTS = load("projects.json")
LABS = sorted(load("labs.json")["labs"], key=lambda l: l["date"], reverse=True)
CERTS = load("certifications.json")

e = html.escape


def url(path):
    """A repo-relative file path as an href (spaces and the like percent-encoded)."""
    return quote(path, safe="/#.-_~")


def nice_date(iso):
    """2026-12-01 -> 1 Dec 2026; a month-only date (2024-11) -> Nov 2024."""
    if len(iso) == 7:
        d = datetime.date.fromisoformat(iso + "-01")
        return f"{d.strftime('%b')} {d.year}"
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%b')} {d.year}"


def todo(value):
    return value is None or value == "TODO"


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


# ---------------------------------------------------------------- nav

THEME_TOGGLE = (
    '<button class="theme-toggle" type="button" aria-label="Switch colour theme">\n'
    '          <svg class="icon-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>\n'
    '          <svg class="icon-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4L6 18M18 6l1.4-1.4"/></svg>\n'
    '        </button>'
)


def section_of(page):
    """Which top-level nav item a page belongs to (None on the home page)."""
    first = page.parts[0]
    if page.name == "projects.html" or first == "Projects":
        return "projects"
    if page.name == "labs.html" or first == "Labs":
        return "labs"
    if first == "Briefings":
        return "briefings"
    if page.name == "certifications.html":
        return "certifications"
    return None


def render_nav(page, up):
    active = section_of(page)
    home = page.as_posix() == "index.html"

    def link(key, href, label):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    about = "#about" if home else f"{up}index.html#about"
    links = [
        link("projects", f"{up}projects.html", "Architecture"),
        link("labs", f"{up}labs.html", "Write-ups"),
        link("briefings", f"{up}Briefings/index.html", "Briefings"),
        link("certifications", f"{up}certifications.html", "Certifications"),
        f'<a href="{about}">About</a>',
        f'<a href="{CONTACT}">Contact</a>',
    ]
    body = "\n      ".join(links)
    return f"""<nav class="site-nav" aria-label="Main">
  <div class="wrap">
    <a class="nav-mark" href="{up or './'}">Hanqin<span>Lyu</span></a>
    <div class="nav-links">
      {body}
      <span class="nav-actions">
        <a class="btn btn-secondary btn-sm" href="{up}{RESUME}">Resume ↓</a>
        {THEME_TOGGLE}
      </span>
    </div>
  </div>
</nav>"""


# ---------------------------------------------------------------- projects

def track_of(key):
    return next(t for t in PROJECTS["tracks"] if t["key"] == key)


def home_card(p, up):
    """Home page: a quiet card – track, title, one line. The whole card is the link."""
    t = track_of(p["track"])
    return f"""<a class="project-card simple-card" href="{up}{url(p['href'])}" data-track="{p['track']}">
        <span class="card-track">{e(t['name'])}</span>
        <h3 class="trim">{e(p['title'])}</h3>
        <p>{e(p['teaser'])}</p>
      </a>"""


def project_card(p, up):
    pill_cls = "status-pill in-progress" if p["planned"] else "status-pill"
    pill = f'<span class="{pill_cls}">{e(p["status"])}</span>'
    tag_html = "".join(f'<span class="tag">{e(t)}</span>' for t in p["tags"])
    cta = "Read the design →" if p["planned"] else "View details →"
    links = f'<span class="card-link">{cta}</span>'
    if p.get("briefing"):
        links += '<span class="card-link card-briefing" data-briefing>60-sec briefing →</span>'
    status = "planned" if p["planned"] else "shipped"
    if not p.get("href"):
        # Planned with no design page yet: a plain card, nothing to click.
        return f"""<div class="project-card no-page" data-status="{status}">
            <div class="card-top">
              <h3>{e(p["title"])}</h3>
              {pill}
            </div>
            <p>{e(p["summary"])}</p>
            <div class="tag-row">{tag_html}</div>
          </div>"""
    return f"""<a class="project-card" href="{up}{url(p['href'])}" data-status="{status}">
            <div class="card-top">
              <h3 class="trim">{e(p["title"])}</h3>
              {pill}
            </div>
            <p>{e(p["summary"])}</p>
            <div class="tag-row">{tag_html}</div>
            <span class="card-links">{links}</span>
          </a>"""


def render_featured(page, up):
    cards = [home_card(p, up) for p in PROJECTS["projects"] if p["featured"]]
    return "<div class=\"card-grid cols-3\">\n      " + "\n      ".join(cards) + "\n    </div>"


def render_project_tracks(page, up):
    """Projects page: tracks down the side, the hovered or selected track's projects beside them.
    Without JavaScript the tab list stays hidden and every panel shows, one after another."""
    tabs, panels = [], []
    for i, t in enumerate(PROJECTS["tracks"]):
        items = [p for p in PROJECTS["projects"] if p["track"] == t["key"]]
        if not items:
            continue
        k = t["key"]
        first = not tabs
        tabs.append(f"""<button class="track-tab" type="button" role="tab" id="tab-{k}" data-track="{k}" aria-controls="panel-{k}" aria-selected="{'true' if first else 'false'}"{'' if first else ' tabindex="-1"'}>
          <span class="track-name">{e(t['name'])}</span>
          <span class="track-count">{plural(len(items), 'project')}</span>
        </button>""")
        cards = "\n          ".join(project_card(p, up) for p in items)
        panels.append(f"""<section class="track-panel" role="tabpanel" id="panel-{k}" data-track="{k}" aria-labelledby="tab-{k}">
        <h2 class="track-title">{e(t['long'])}</h2>
        <p class="track-blurb">{e(t['blurb'])}</p>
        <div class="track-cards">
          {cards}
        </div>
      </section>""")
    return f"""<div class="tracks" data-tracks data-active="{PROJECTS['tracks'][0]['key']}">
      <div class="track-list" role="tablist" aria-label="Project tracks" aria-orientation="vertical" hidden>
        {chr(10).join('        ' + x if j else x for j, x in enumerate(tabs))}
      </div>
      <div class="track-panels">
      {chr(10).join('      ' + x if j else x for j, x in enumerate(panels))}
      </div>
    </div>"""


def render_project_total(page, up):
    return str(len(PROJECTS["projects"]))


def render_project_split(page, up):
    shipped = sum(not p["planned"] for p in PROJECTS["projects"])
    planned = sum(p["planned"] for p in PROJECTS["projects"])
    return f"{shipped} shipped, {planned} planned"


# ---------------------------------------------------------------- labs

def render_latest_labs(page, up):
    rows = []
    for lab in LABS[:HOME_LABS]:
        rows.append(f"""<a class="lab-row" href="{up}{url(lab['href'])}" data-cat="{CAT_KEY[lab['category']]}">
        <span class="cat-label">{e(lab['category'])}</span>
        <span class="lab-title">{e(lab['short'])}</span>
        <span class="lab-tags"><span class="tag">{e(lab['attack'][0])}</span><span class="tag">{e(lab['tools'][0])}</span></span>
        <span class="card-link">Read →</span>
      </a>""")
    return '<div class="lab-list">\n      ' + "\n      ".join(rows) + "\n    </div>"


def render_lab_stats(page, up):
    techniques = {t for lab in LABS for t in lab["attack"]}
    track = LABS[0]["track"] if LABS else "–"
    stats = [(str(len(LABS)), "Write-ups published"),
             (str(len(techniques)), "ATT&CK techniques"),
             (track, "Current track")]
    items = "\n      ".join(f'<div class="stat"><b>{e(v)}</b><span>{e(k)}</span></div>' for v, k in stats)
    return f'<div class="stat-row">\n      {items}\n    </div>'


CATEGORIES = load("labs.json")["categories"]
CAT_KEY = {c["name"]: c["key"] for c in CATEGORIES}
for _lab in LABS:
    assert _lab["category"] in CAT_KEY, f"{_lab['title']}: category {_lab['category']!r} is not in labs.json categories"


def render_lab_filters(page, up):
    chips = [f'<button class="filter-chip" type="button" data-cat="all" aria-pressed="true">All <span class="count">{len(LABS)}</span></button>']
    for c in CATEGORIES:
        n = sum(lab["category"] == c["name"] for lab in LABS)
        if n:
            chips.append(f'<button class="filter-chip" type="button" data-cat="{c["key"]}" aria-pressed="false">{e(c["name"])} <span class="count">{n}</span></button>')
    chips = "\n      ".join(chips)
    return f"""<div class="lab-filters" role="group" aria-label="Filter write-ups by category" hidden>
      {chips}
      <span class="filter-status" role="status" aria-live="polite"></span>
    </div>"""


def render_lab_rows(page, up):
    order = {c["name"]: i for i, c in enumerate(CATEGORIES)}
    rows = []
    for lab in sorted(LABS, key=lambda l: order[l["category"]]):  # LABS is newest first; sort is stable
        attack = "<br>".join(e(t) for t in lab["attack"])
        tools = ", ".join(e(t) for t in lab["tools"])
        key = CAT_KEY[lab["category"]]
        rows.append(f"""<tr data-cat="{key}">
          <td><a class="lab-name" href="{up}{url(lab['href'])}">{e(lab['title'])}</a><span class="lab-sub">{e(lab['subtitle'])}</span><span class="lab-src">{e(lab['platform'])} · {e(lab['difficulty'])}</span></td>
          <td><span class="cat-label">{e(lab['category'])}</span></td>
          <td class="mono">{attack}</td>
          <td>{tools}</td>
          <td class="nowrap"><a class="card-link" href="{up}{url(lab['href'])}">Read<span class="sr-only"> the {e(lab['title'])} write-up</span> →</a></td>
        </tr>""")
    return "\n        ".join(rows)


# ---------------------------------------------------------------- tools (labs.html)

TOOLS = load("tools.json")["tools"]
LAB_BY_PAGE = {Path(lab["href"]).stem: lab for lab in LABS}
TOOLS_NOTE = ("Each row links only to the labs where that command was a distinct, documented step. "
              "A lab missing from a row doesn't mean the tool wasn't used there – only that it wasn't "
              "a standalone step in that write-up.")
CHEVRON = '<svg class="tool-chevron" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'


def inline_md(text):
    """`code`, **strong** and *em* in tools.json text -> HTML (escaped first)."""
    out = e(text)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", out)


def tool_labs(tool):
    """The labs a tool card counts: from labs.json tools, or from the labs its rows link to."""
    if tool["count"] == "labs":
        return [lab for lab in LABS if tool["name"] in lab["tools"]]
    pages = {p for row in tool["rows"] for p in row["used_in"]}
    return [lab for lab in LABS if Path(lab["href"]).stem in pages]


def check_tool_anchors():
    """Every Used-in link must land on an id="use-<tool>-<row>" in the write-up page."""
    problems = []
    for tool in TOOLS:
        counted = {Path(lab["href"]).stem for lab in tool_labs(tool)}
        for row in tool["rows"]:
            for p in row["used_in"]:
                if p not in LAB_BY_PAGE:
                    problems.append(f"{tool['key']}/{row['slug']}: no lab {p!r} in labs.json")
                    continue
                if p not in counted:
                    problems.append(f"{tool['key']}/{row['slug']}: {p} does not list {tool['name']!r} in labs.json tools")
                anchor = f'id="use-{tool["key"]}-{row["slug"]}"'
                if anchor not in (ROOT / LAB_BY_PAGE[p]["href"]).read_text(encoding="utf-8"):
                    problems.append(f"{tool['key']}/{row['slug']}: {LAB_BY_PAGE[p]['href']} has no {anchor}")
    if problems:
        raise SystemExit("tools.json links that don't resolve:\n  " + "\n  ".join(problems))


def render_lab_tools(page, up):
    cards = []
    for tool in TOOLS:
        key = tool["key"]
        rows = []
        for row in tool["rows"]:
            links = ", ".join(
                f'<a href="{up}{url(LAB_BY_PAGE[p]["href"])}#use-{key}-{row["slug"]}">{e(LAB_BY_PAGE[p]["title"])}</a>'
                for p in row["used_in"])
            rows.append(f"""<tr id="tool-{key}-{row['slug']}">
                <td class="tool-cmd">{inline_md(row['cmd'])}</td>
                <td>{inline_md(row['purpose'])}</td>
                <td class="tool-used">{links}</td>
              </tr>""")
        note = f'<span class="tool-note">{e(tool["note"])}</span>' if tool.get("note") else ""
        verb = tool.get("verb", "Used in")  # KQL: "Written for" - the queries were never run in the labs
        rows = "\n              ".join(rows)
        cards.append(f"""<div class="tool-card" id="tool-{key}">
        <h3><button class="tool-head" type="button" aria-expanded="true" aria-controls="tool-{key}-body">
          <span class="tool-name">{e(tool['name'])}</span>
          <span class="tool-tagline">{e(tool['tagline'])}{note}</span>
          <span class="tool-count">{e(verb)} {plural(len(tool_labs(tool)), 'lab')}</span>
          {CHEVRON}
        </button></h3>
        <div class="tool-body" id="tool-{key}-body">
          <table class="metrics-table tool-table">
            <thead><tr><th scope="col">Command / filter</th><th scope="col">Purpose</th><th scope="col">{e(verb)}</th></tr></thead>
            <tbody>
              {rows}
            </tbody>
          </table>
        </div>
      </div>""")
    cards = "\n      ".join(cards)
    return f"""<section class="lab-tools" id="tools" aria-labelledby="tools-title">
      <div class="section-head">
        <h2 id="tools-title">Tools</h2>
        <p>The commands and filters from the write-ups, each linked to the step where I used it.</p>
      </div>
      <div class="tools-bar">
        <p class="table-note">{e(TOOLS_NOTE)}</p>
        <button class="btn btn-secondary btn-sm tools-toggle" type="button" hidden>Expand all</button>
      </div>
      {cards}
    </section>"""


# ---------------------------------------------------------------- certifications

def cert_row(c):
    earned = c["status"] == "earned"
    badge_cls = "badge verified" if earned else "badge in-progress"
    if earned:
        verb = c.get("verb", "Earned")
        when = f'{verb} {"date TODO" if todo(c.get("date")) else nice_date(c["date"])}'
    else:
        when = "In progress"
    issuer = "Institution TODO" if todo(c.get("issuer")) else e(c["issuer"])
    meta = [issuer, when]
    if c.get("score"):
        meta.append(f'Score {e(c["score"])}')
    verify = ""
    if earned and not todo(c.get("verify")) and c.get("verify"):
        verify = f'<a class="card-link" href="{e(c["verify"])}">Verify<span class="sr-only"> {e(c["code"])}</span> →</a>'
    return f"""<div class="cert-row">
        <span class="{badge_cls}">{e(c['code'])}</span>
        <div class="cert-body"><div class="cert-name">{e(c['name'])}</div><div class="cert-meta">{' · '.join(meta)}</div></div>
        {verify}
      </div>""".replace("\n        \n", "\n")


def render_cert_groups(page, up):
    out = []
    for g in CERTS["groups"]:
        rows = "\n      ".join(cert_row(c) for c in g["items"])
        out.append(f"""<section class="cert-group">
      <h2>{e(g['name'])}</h2>
      {rows}
    </section>""")
    return "\n    ".join(out)


# ---------------------------------------------------------------- driver

RENDERERS = {
    "nav": render_nav,
    "featured": render_featured,
    "project-tracks": render_project_tracks,
    "project-total": render_project_total,
    "project-split": render_project_split,
    "latest-labs": render_latest_labs,
    "lab-stats": render_lab_stats,
    "lab-rows": render_lab_rows,
    "lab-filters": render_lab_filters,
    "lab-tools": render_lab_tools,
    "cert-groups": render_cert_groups,
}
INLINE = {"project-total", "project-split"}


def build_page(path):
    page = path.relative_to(ROOT)
    up = "../" * (len(page.parts) - 1)
    src = path.read_text(encoding="utf-8")

    def fill(m):
        name = m.group(2)
        if name not in RENDERERS:
            raise SystemExit(f"{page}: unknown region build:{name}")
        body = RENDERERS[name](page, up)
        if name in INLINE:
            return f"{m.group(1)}{body}{m.group(4)}"
        line_start = src.rfind("\n", 0, m.start()) + 1
        indent = src[line_start:m.start()] if src[line_start:m.start()].isspace() else ""
        return f"{m.group(1)}\n{indent}{body}\n{indent}{m.group(4)}"

    out = MARKER.sub(fill, src)
    out = IMG_TAG.sub(lambda m: stamp_img_size(m.group(0), path.parent), out)
    out = ASSET_LINK.sub(lambda m: f'{m.group(1)}{m.group(2)}?v={asset_version(m.group(2))}"', out)
    return src, out


# Image sizes: every local <img> gets width/height from the file itself, so the browser reserves
# the space before a lazy screenshot loads. Without it, a link to a step lower down a write-up
# (#flag-3, #use-…) lands, then the screenshots above it load and push the step off screen.
# CSS still scales the images (height: auto); the attributes only fix the aspect ratio.
IMG_TAG = re.compile(r"<img\b[^>]*>")
_sizes = {}


def image_size(file):
    """(width, height) of a PNG or JPEG, read from its header; None for anything else."""
    if file not in _sizes:
        data = file.read_bytes()
        size = None
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            size = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
        elif data[:2] == b"\xff\xd8":
            i = 2
            while i + 9 < len(data) and data[i] == 0xFF:
                marker, length = data[i + 1], int.from_bytes(data[i + 2:i + 4], "big")
                if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):  # start of frame
                    size = int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
                    break
                i += 2 + length
        _sizes[file] = size
    return _sizes[file]


def stamp_img_size(tag, folder):
    src = re.search(r'\bsrc="([^"]+)"', tag)
    if not src or re.match(r"[a-z]+:|//", src.group(1)):
        return tag
    file = (folder / src.group(1)).resolve()
    if not file.is_file():
        raise SystemExit(f"missing image: {file.relative_to(ROOT)}")
    size = image_size(file)
    if not size:
        return tag
    tag = re.sub(r'\s(?:width|height)="\d+"', "", tag)
    return tag.replace("<img ", f'<img width="{size[0]}" height="{size[1]}" ', 1)


_versions = {}


def asset_version(name):
    if name not in _versions:
        _versions[name] = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()[:8]
    return _versions[name]


def pages():
    for pattern in ("*.html", "Projects/*.html", "Labs/*.html", "Briefings/*.html"):
        yield from sorted(ROOT.glob(pattern))


def main():
    check = "--check" in sys.argv[1:]
    check_tool_anchors()
    stale = []
    for path in pages():
        old, new = build_page(path)
        if old != new:
            stale.append(path.relative_to(ROOT).as_posix())
            if not check:
                path.write_text(new, encoding="utf-8")
    verb = "out of date" if check else "updated"
    for p in stale:
        print(f"{verb}: {p}")
    if check and stale:
        print("Run: python3 build.py")
        sys.exit(1)
    if not stale:
        print("All pages up to date.")


if __name__ == "__main__":
    main()
