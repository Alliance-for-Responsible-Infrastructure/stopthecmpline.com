# stopthecmpline.com

The CMP campaign site of the Alliance for Responsible Infrastructure (ARI). Static HTML for GitHub Pages, served from `docs/`.

- **Edit:** change the block in `pages/`, run `python3 build.py`, check the pages, commit and push. Don't edit `docs/*.html` directly.
- **Files:** images are in `docs/assets/`, PDFs in `docs/s/` (same addresses as on the old Squarespace site).
- **Meeting dates:** edit `meetings.py` (one list for the top bar, home cards and Take Action). Sources are in its header.
- **Date cards** carry `data-until="YYYY-MM-DD"` and hide themselves after that date.
- **Preview mode:** `PREVIEW = True` in `build.py` keeps search engines out. It is `False` on the live site.
- **Domain:** `build.py` writes `docs/CNAME` (`www.stopthecmpline.com`). DNS is at Squarespace.
- **Charter:** the PDF in `docs/s/` is a labeled excerpt. Don't replace it with the full version.
- **Copy rules:** follow the ARI communications guide and run its copy check on any change. Nothing internal, confidential or under a protective order goes in this repository.
