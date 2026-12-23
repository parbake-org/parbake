#!/usr/bin/env python3
"""Build the Parbake website into site/dist/.

Pages are HTML fragments in site/pages/ whose first line is a metadata comment:
  <!-- {"title": "...", "description": "...", "nav": "scale"} -->
Spec pages are generated from the Markdown in ../spec and ../GOVERNANCE.md.
Placeholders inside fragments: {{tray:interactive}}, {{tray:8}}, {{points}}, {{agents-snippet}}.
site/agents.md becomes /agents.md, the build guide for AI coding agents (see agents_md()).

Usage: python3 site/build.py   (needs the 'markdown' package for the spec pages)
"""
import html
import json
import re
import shutil
from pathlib import Path

import markdown

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
DIST = SITE / "dist"

NAV = [("why", "Why Parbake", "essay.html"), ("scale", "The scale", "scale.html"), ("fit", "Fit & finish", "fit.html"),
       ("skills", "Run it yourself", "skills.html"),
       ("buyers", "Buyers", "buyers.html"), ("publishers", "Publishers", "publishers.html"),
       ("assessors", "Assessors", "accreditation.html"), ("spec", "Spec", "spec.html"),
       ("faq", "FAQ", "faq.html"), ("about", "About", "about.html")]

# The ten points (spec v0.1 §5). One source for tray, cards and badge.
POINTS = [
    ("journeys", "Journeys", "User journeys are specified",
     "Every task each role can do is declared in parbake.yaml, with steps and acceptance criteria."),
    ("proven", "Proven", "Journeys are verified by tests",
     "Every core journey has an end-to-end browser test that passes in CI."),
    ("tested", "Tested", "The code is tested",
     "Unit and integration tests run on every change, with at least 60% coverage."),
    ("deployable", "Deployable", "Build and deploy are reproducible",
     "One command builds it from a clean checkout; deployment and configuration are code."),
    ("secured", "Secured", "Security has been scanned",
     "Code, dependency, secrets, container and live-app scans, with no open critical or high issues."),
    ("performant", "Performant", "Performance has been tested",
     "Declared targets for users, response time and data volume, proven by a load test."),
    ("operable", "Operable", "It can be run and recovered",
     "Logs, health checks and metrics, a runbook, and a backup that has actually been restored."),
    ("documented", "Documented", "People can use and run it",
     "A user guide for every core journey, plus admin, architecture and API documentation."),
    ("finishable", "Finishable", "AI can safely finish it",
     "Agent instructions, declared extension points, and a recorded trial of an AI agent customising it."),
    ("compliant", "Compliant", "It is clean to adopt",
     "Clear licence and SBOM, a personal-data inventory, and WCAG 2.2 AA on the core journeys."),
]

ROLL = ('<svg class="roll" viewBox="0 0 120 84" aria-hidden="true">'
        '<ellipse cx="60" cy="72" rx="48" ry="8" class="sh"/>'
        '<path d="M14 54C10 30 36 12 60 12s50 18 46 42c-2 12-20 16-46 16S16 66 14 54Z" class="bun"/>'
        '<path d="M24 50C24 32 42 20 60 19" class="hi"/>'
        '<path d="M40 30l10 16M56 25l10 18M72 26l9 15" class="sc"/></svg>')


def tray(mode):
    """mode 'interactive' -> buttons, all lit; a number -> static tray with that many lit."""
    # 'example' = the worked example used across the site: PB8 without Performant and Compliant.
    off = {"performant", "compliant"} if mode == "example" else set()
    cells = []
    for pid, name, _, _ in POINTS:
        on = "par" if pid in off else "met"
        if mode == "interactive":
            cells.append(f'<button type="button" class="cell {on}" data-p="{pid}" aria-pressed="true">'
                         f'{ROLL}<span>{name}</span></button>')
        else:
            cells.append(f'<div class="cell {on}" title="{name}">{ROLL}<span>{name}</span></div>')
    cls = "tray live" if mode == "interactive" else "tray"
    return f'<div class="{cls}" role="group" aria-label="The ten Parbake points">{"".join(cells)}</div>'


def points_cards():
    out = []
    for i, (pid, name, line, detail) in enumerate(POINTS, 1):
        out.append(f'<article class="pt" id="{pid}"><div class="pt-roll met">{ROLL}</div>'
                   f'<div><h3>{name} <small>point {i}</small></h3><p class="lead">{line}.</p>'
                   f'<p>{detail}</p></div></article>')
    return '<div class="pts">' + "".join(out) + "</div>"


def page(meta, body, current, name="index.html"):
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{href}"{cur if key == current else ""}>{label}</a>'
                  for key, label, href in NAV)
    title = meta["title"]
    full_title = "Parbake" if current == "home" else f"{title} · Parbake"
    tpl = (SITE / "templates" / "base.html").read_text()
    url = "https://parbake.org/" + ("" if name == "index.html" else name)
    return (tpl.replace("{{title}}", html.escape(full_title))
               .replace("{{url}}", url)
               .replace("{{og_type}}", meta.get("og_type", "website"))
               .replace("{{description}}", html.escape(meta["description"]))
               .replace("{{nav}}", nav)
               .replace("{{body}}", body))


# The build checklist and the agent-instructions snippet live in the parbake-build skill, so the
# skill, /agents.md and the Run it yourself page always say the same thing.
BUILD_REFS = ROOT / "parbake-skills/skills/parbake-build/references"
SPEC = ROOT / "spec/parbake-v0.1.md"


def snippet():
    return (BUILD_REFS / "agents-snippet.md").read_text().strip()


def agents_md():
    """Plain Markdown for AI coding agents: framing + build checklist + spec section 5 verbatim."""
    spec = SPEC.read_text()
    m = re.search(r"^## 5\. The ten points\n.*?(^### 1\..*?)(?=^## 6\.)", spec, re.S | re.M)
    if not m or len(re.findall(r"^### \d+\.", m.group(1), re.M)) != 10:
        raise SystemExit("agents.md: could not find the ten points in spec section 5")
    version = re.search(r"parbake-(v[\d.]+)\.md$", SPEC.name).group(1)
    # Demote the checklist's headings one level so they sit under the page's own title.
    checklist = re.sub(r"^(#+) ", r"#\1 ", (BUILD_REFS / "build-checklist.md").read_text().strip(), flags=re.M)
    return ((SITE / "agents.md").read_text()
            .replace("{{version}}", version)
            .replace("{{snippet}}", snippet())
            .replace("{{checklist}}", checklist)
            .replace("{{points}}", m.group(1).strip()))


def render(body):
    body = body.replace("{{points}}", points_cards())
    body = body.replace("{{agents-snippet}}", html.escape(snippet()))
    return re.sub(r"\{\{tray:(\w+)\}\}", lambda m: tray(m.group(1)), body)


def md_page(src, title, description, intro=""):
    text = Path(src).read_text()
    text = re.sub(r"^# .*\n", "", text, count=1)  # page supplies its own h1
    body_html = markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "sane_lists"])
    body = (f'<section class="band doc"><div class="wrap narrow"><h1>{title}</h1>{intro}'
            f'{body_html}</div></section>')
    return {"title": title, "description": description}, body


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(SITE / "assets", DIST / "assets")
    for f in (SITE / "public").iterdir():
        shutil.copy(f, DIST / f.name)

    for frag in sorted((SITE / "pages").glob("*.html")):
        raw = frag.read_text()
        first, rest = raw.split("\n", 1)
        meta = json.loads(first.strip()[4:-3])
        (DIST / frag.name).write_text(page(meta, render(rest), meta.get("nav", ""), frag.name))

    note = ('<p class="note">Draft for review. The text below is generated from the specification '
            'source, so it always matches the current version.</p>')
    specs = [
        ("spec.html", ROOT / "spec/parbake-v0.1.md", "Parbake v0.1 specification",
         "The full Parbake v0.1 specification: vocabulary, the ten points and their evidence, "
         "level calculation, tiers, freshness, conformance and third-party assessments.", note +
         '<p class="note">Companion: <a href="spec-fit.html">Parbake Fit v0.1</a> · '
         '<a href="governance.html">Governance</a></p>'),
        ("spec-fit.html", ROOT / "spec/parbake-fit-v0.1.md", "Parbake Fit v0.1",
         "The Parbake Fit method: requirements interview, journey matching, fit score and finish "
         "estimate.", note),
        ("governance.html", ROOT / "GOVERNANCE.md", "Governance",
         "How Parbake is governed: stewardship by ToolTwist, disclosure, licences, the name, "
         "and how changes are made.", ""),
    ]
    for name, src, title, desc, intro in specs:
        meta, body = md_page(src, title, desc, intro)
        (DIST / name).write_text(page(meta, body, "spec" if name != "governance.html" else "about", name))

    # The founding essay: Markdown in site/essays/, with a byline under the title.
    byline = ('<p class="note">By Philip Callender, CEO of ToolTwist · 22 December 2026 · '
              'First published at parbake.org</p>')
    meta, body = md_page(SITE / "essays/parbaked-not-half-baked.md",
                         "Parbaked, not half-baked: the case for unfinished software",
                         "Why the best business software now stops on purpose at about 85%, and what a "
                         "buyer needs before trusting software that arrives unfinished. By Philip Callender.",
                         byline)
    meta["og_type"] = "article"
    (DIST / "essay.html").write_text(page(meta, body, "why", "essay.html"))

    # For AI coding agents: the build guide, and the manifest schema at the URL its $id names.
    (DIST / "agents.md").write_text(agents_md())
    schema_dir = DIST / "schema/0.1"
    schema_dir.mkdir(parents=True)
    shutil.copy(ROOT / "manifest/parbake.schema.json", schema_dir / "parbake.schema.json")

    # Search-engine and AI-crawler files: every crawler is welcome, and the sitemap lists every page.
    import datetime
    today = datetime.date.today().isoformat()
    urls = sorted(p.name for p in DIST.glob("*.html") if p.name != "404.html")
    urls.remove("index.html")
    entries = [("https://parbake.org/", "1.0")] + [(f"https://parbake.org/{u}", "0.8") for u in urls]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"  <url><loc>{loc}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>"
                for loc, pr in entries]
    sitemap.append("</urlset>")
    (DIST / "sitemap.xml").write_text("\n".join(sitemap) + "\n")
    (DIST / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: https://parbake.org/sitemap.xml\n")

    print("built", len(list(DIST.glob("*.html"))), "pages into", DIST)


if __name__ == "__main__":
    main()
