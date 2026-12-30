#!/usr/bin/env python3
"""Build stopthecmpline.com: wraps each pages/*.html block in a full HTML page in docs/.

Each file in pages/ is one self-contained block (CSS + HTML + JS), the same blocks that
were pasted into Squarespace until Dec 2026. Edit the block, run `python3 build.py`,
check the pages in a browser, then commit and push (GitHub Pages serves docs/).
"""
import json
from html import escape
from pathlib import Path

from meetings import cards

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
SITE = "https://www.stopthecmpline.com"
PREVIEW = False  # True keeps search engines out

# source block: (output file, address, search title, search description). Addresses match the old
# Squarespace ones. Titles name Greater Portland so searches tell this project from the NECEC corridor.
PAGES = {
    "home": ("index.html", "/", "Stop the CMP Line: Greater Portland Transmission Upgrades",
             "CMP plans a 115 kV transmission line through Cumberland, Falmouth and Portland, Maine. See the route, the impacts, and why it needs independent review."),
    "independent-review": ("independent-review.html", "/independent-review", "Why CMP's Portland Transmission Project Needs Independent Review",
             "CMP identifies the need, proposes the solution and earns a return on what it builds. See who is questioning the need for its Greater Portland project."),
    "the-case": ("the-case.html", "/the-case", "CMP's 115 kV Line: Route Map, Cost and Alternatives",
             "What CMP proposes in Maine PUC Docket 2025-00276: the route map, the $547 million Phase 1 estimate, and the alternatives, including rail and highway corridors."),
    "impacts": ("impacts.html", "/impacts", "CMP Transmission Line Impacts: Property, Schools, Environment",
             "What CMP's proposed line would mean for private property, the Falmouth school campus, conserved land, wildlife and customer costs in Greater Portland."),
    "ari-safety-concerns": ("ari-safety-concerns.html", "/ari-safety-concerns", "Transmission Line Health and Safety: EMF, Herbicides, Wildfire",
             "Questions about electromagnetic fields, herbicide use and wildfire risk along CMP's proposed Greater Portland transmission line, with sources."),
    "take-action": ("take-action.html", "/take-action", "Take Action on the CMP Line: Comment, Meetings, Petition",
             "How to file a Maine PUC comment on CMP's Greater Portland transmission line, speak at a town meeting, write a letter or volunteer."),
    "resources": ("resources.html", "/resources", "CMP Transmission Line Documents, Guides and Filings",
             "Guides, handouts and key filings on CMP's Greater Portland Transmission Upgrades, Maine PUC Docket 2025-00276."),
}
# Tells search engines this site is published by ARI (same @id as on ariforme.org).
JSONLD = json.dumps({
    "@context": "https://schema.org", "@type": "WebSite", "name": "Stop the CMP Line", "url": SITE + "/",
    "publisher": {"@type": "Organization", "@id": "https://ariforme.org/#organization",
                  "name": "Alliance for Responsible Infrastructure", "alternateName": "ARI", "url": "https://ariforme.org/"},
})
# old Squarespace addresses that should keep working
REDIRECTS = {"new-page": "/", "home-preview": "/", "new-page-1": "/resources", "home": "/"}

for name, (out, path, title, desc) in PAGES.items():
    block = (ROOT / "pages" / f"{name}.html").read_text(encoding="utf-8")
    # Meeting cards come from meetings.py. Pages without a visible list carry them hidden, for the dates bar.
    for empty in ('<div class="cals"></div>', "<div hidden></div>"):
        block = block.replace(empty, empty.replace("></div>", f">{cards()}</div>"))
    if cards() not in block:
        raise SystemExit(f"{name}: no place for the meeting cards")
    jsonld = f'<script type="application/ld+json">{JSONLD}</script>\n' if path == "/" else ""
    robots = '<meta name="robots" content="noindex, nofollow">\n' if PREVIEW else ""
    (OUT / out).write_text(f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{robots}<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/assets/favicon.png">
<meta property="og:site_name" content="Stop the CMP Line">
<meta property="og:title" content="{escape(title)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}/assets/cmp-figure9-rendering.jpg">
<meta name="twitter:card" content="summary">
{jsonld}<style>form.signup button,#signupBtn{{font-size:18px}}@media(min-width:821px) and (max-width:1280px){{.nav nav .nav-ari{{display:none}}}}</style>
</head>
<body>
{block}</body>
</html>
""", encoding="utf-8")

for old, new in REDIRECTS.items():
    (OUT / f"{old}.html").write_text(
        f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title>'
        f'<meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="{SITE}{new}"></head>'
        f'<body><a href="{new}">This page has moved.</a></body></html>\n', encoding="utf-8")

(OUT / "404.html").write_text(
    '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Page not found — ARI</title></head>'
    '<body style="font:18px/1.5 sans-serif;max-width:32rem;margin:15vh auto;padding:0 1rem">'
    '<h1>Page not found</h1><p><a href="/">Go to the Stop the CMP Line home page</a></p></body></html>\n', encoding="utf-8")
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{SITE}{p}</loc></url>\n" for _, p, *_ in PAGES.values()) + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\n" + ("Disallow: /\n" if PREVIEW else f"Allow: /\nSitemap: {SITE}/sitemap.xml\n"))
(OUT / ".nojekyll").write_text("")
(OUT / "CNAME").write_text("www.stopthecmpline.com")  # custom domain for GitHub Pages
print("built", len(PAGES), "pages")
