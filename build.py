#!/usr/bin/env python3
"""Build stopthecmpline.com: wraps each pages/*.html block in a full HTML page in docs/.

Each file in pages/ is one self-contained block (CSS + HTML + JS), the same blocks that
were pasted into Squarespace until Dec 2026. Edit the block, run `python3 build.py`,
check the pages in a browser, then commit and push (GitHub Pages serves docs/).
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
SITE = "https://www.stopthecmpline.com"
PREVIEW = False  # True keeps search engines out

DESC = ("Advocate for responsible infrastructure investments and community impact awareness. "
        "Join us to protect local neighborhoods from proposed high-voltage transmission line projects.")
# source block: (output file, address, title). Addresses match the old Squarespace ones.
PAGES = {
    "home": ("index.html", "/", "ARI | Support Community Preservation Today"),
    "independent-review": ("independent-review.html", "/independent-review", "Independent Review — ARI"),
    "the-case": ("the-case.html", "/the-case", "The Case — ARI"),
    "impacts": ("impacts.html", "/impacts", "Impacts — ARI"),
    "ari-safety-concerns": ("ari-safety-concerns.html", "/ari-safety-concerns", "Health & Safety — ARI"),
    "take-action": ("take-action.html", "/take-action", "Take Action — ARI"),
    "resources": ("resources.html", "/resources", "Resources — ARI"),
}
# old Squarespace addresses that should keep working
REDIRECTS = {"new-page": "/", "home-preview": "/", "new-page-1": "/resources", "home": "/"}

for name, (out, path, title) in PAGES.items():
    block = (ROOT / "pages" / f"{name}.html").read_text(encoding="utf-8")
    robots = '<meta name="robots" content="noindex, nofollow">\n' if PREVIEW else ""
    (OUT / out).write_text(f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(DESC)}">
{robots}<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/assets/favicon.png">
<meta property="og:site_name" content="ARI">
<meta property="og:title" content="{escape(title)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:description" content="{escape(DESC)}">
<meta property="og:image" content="{SITE}/assets/cmp-figure9-rendering.jpg">
<meta name="twitter:card" content="summary">
<style>form.signup button,#signupBtn{{font-size:18px}}</style>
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
    + "".join(f"<url><loc>{SITE}{p}</loc></url>\n" for _, p, _ in PAGES.values()) + "</urlset>\n", encoding="utf-8")
(OUT / ".nojekyll").write_text("")
(OUT / "CNAME").write_text("www.stopthecmpline.com\n")  # custom domain for GitHub Pages
print("built", len(PAGES), "pages")
