#!/usr/bin/env python3
"""Write data/pages.json: one record per public page of biblyx.com. Standard library only.

    python3 tools/pages_json.py            write data/pages.json from the built site
    python3 tools/pages_json.py --check    exit 1 if data/pages.json is out of date

Step 1 of the site's central data (dil-okuma-app docs, round 6 §7): the record is read
from the pages as they are built today (the HTML files in the repo) plus build.py's own
story and guide data. Nothing here changes a page; build.py does not read this file yet.

Fields per page:
  url          canonical URL
  file         the file in the repo that is served for it
  type         home | guide | guide hub | whats new | story library | story | legal
  group        what ties the language versions of one page together
               (guide slug, story slug, "home", "hub", "library:<src>", legal file stem)
  site_lang    the language the page is written in (<html lang>)
  learn_lang   the language the reader learns on this page (story collection or guide topic),
               or null for pages about the app in general
  level        CEFR level of a story page, else null
  title, h1, description, canonical, robots
  hreflang     {lang: url} as written in the page
  in_sitemap   whether sitemap.xml lists it
  queries      main search queries this page targets (empty until filled in by hand
               or from Keyword Planner data; kept when the file is regenerated)
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True  # importing build must not touch the tracked __pycache__
sys.path.insert(0, str(ROOT))
import build  # noqa: E402  (reuses the site's own URL rules, so the two never disagree)

OUT = ROOT / "data" / "pages.json"
SKIP_DIRS = {"assets", "screens", "tools", "guides", "data", "__pycache__", ".git"}
LEGAL = {"privacy-policy.html", "terms.html", "account-deletion.html"}

# The language a guide teaches (by guide folder name). Others are about the app in general.
GUIDE_LEARN = {
    "english-books-for-beginners": "en",
    "learn-french-by-reading": "fr",
    "learn-german-by-reading": "de",
    "learn-italian-by-reading": "it",
    "learn-spanish-by-reading": "es",
}


def first(pattern, text):
    m = re.search(pattern, text, re.S | re.I)
    return html.unescape(m.group(1).strip()) if m else None


def read_page(path: Path) -> dict:
    t = path.read_text(encoding="utf-8")
    h1 = first(r"<h1[^>]*>(.*?)</h1>", t)
    return {
        "site_lang": first(r'<html[^>]*\blang="([^"]+)"', t),
        "title": first(r"<title>(.*?)</title>", t),
        "h1": re.sub(r"<[^>]+>", "", h1).strip() if h1 else None,
        "description": first(r'<meta\s+name="description"\s+content="([^"]*)"', t),
        "canonical": first(r'<link\s+rel="canonical"\s+href="([^"]+)"', t),
        "robots": first(r'<meta\s+name="robots"\s+content="([^"]*)"', t),
        "hreflang": {m.group(1): m.group(2) for m in re.finditer(
            r'<link\s+rel="alternate"\s+hreflang="([^"]+)"\s+href="([^"]+)"', t)},
    }


def norm(url: str) -> str:
    return url.rstrip("/") if url else url


def known_pages() -> dict:
    """url -> (type, group, learn_lang, level) from build.py's own data."""
    build.CTX["colls"] = {src: build.load_stories(folder, src) for src, folder in build.STORY_FOLDERS.items()}
    build.CTX["library"], build.CTX["stories"] = build.CTX["colls"]["en"]
    guides = build.load_guides(False)
    build.CTX["guides"] = guides
    k = {}
    for slug, pages in guides.items():
        for lang, (meta, _body) in pages.items():
            typ = "whats new" if slug == "whats-new" else "guide"
            k[norm(build.url_for(lang, meta["path"]))] = (typ, slug, GUIDE_LEARN.get(slug), None)
    for lang in build.LANGS:
        k[norm(build.hub_url(lang))] = ("guide hub", "hub", None, None)
        k[norm(build.home_url(lang))] = ("home", "home", None, None)
    for src, (libs, stories) in build.CTX["colls"].items():
        for lang, lib in libs.items():
            k[norm(build.url_for(lang, lib["path"]))] = ("story library", f"library:{src}", src, None)
            for story in stories.values():
                if lang in story["langs"]:
                    k[norm(build.story_url(lang, story))] = ("story", story["slug"], src, story.get("level"))
    return k


def sitemap_urls() -> set:
    t = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    return {norm(u) for u in re.findall(r"<loc>([^<]+)</loc>", t)}


def html_files():
    for p in sorted(ROOT.rglob("*.html")):
        rel = p.relative_to(ROOT)
        if rel.parts[0] in SKIP_DIRS:
            continue
        yield rel


def generate(old: dict) -> list:
    known, in_map = known_pages(), sitemap_urls()
    keep = {r["url"]: r.get("queries", []) for r in old.get("pages", [])} if old else {}
    rows = []
    for rel in html_files():
        info = read_page(ROOT / rel)
        url = info["canonical"]
        if not url:
            continue  # not a public page (e.g. a verification file)
        typ, group, learn, level = known.get(norm(url), (None, None, None, None))
        if rel.name in LEGAL:
            typ, group = "legal", rel.stem
        if typ is None:
            typ, group = "other", str(rel)
        rows.append({
            "url": url, "file": str(rel), "type": typ, "group": group,
            "site_lang": info["site_lang"], "learn_lang": learn, "level": level,
            "title": info["title"], "h1": info["h1"], "description": info["description"],
            "canonical": url, "robots": info["robots"], "hreflang": info["hreflang"],
            "in_sitemap": norm(url) in in_map, "queries": keep.get(url, []),
        })
    rows.sort(key=lambda r: (r["type"], r["group"], r["site_lang"] or ""))
    return rows


def render(rows: list) -> str:
    return json.dumps({"version": 1, "pages": rows}, ensure_ascii=False, indent=1) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    rows = generate(old)
    text = render(rows)
    problems = []
    urls = [r["url"] for r in rows]
    if len(urls) != len(set(urls)):
        problems.append("two files claim the same canonical URL")
    missing = sitemap_urls() - {norm(u) for u in urls}
    if missing:
        problems.append(f"in sitemap.xml but no page found: {sorted(missing)[:5]}")
    other = [r["file"] for r in rows if r["type"] == "other"]
    if other:
        problems.append(f"pages of unknown type: {other[:5]}")
    for p in problems:
        print("problem:", p)
    if args.check:
        same = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print("data/pages.json is", "up to date" if same else "OUT OF DATE")
        return 0 if same and not problems else 1
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    by = {}
    for r in rows:
        by[r["type"]] = by.get(r["type"], 0) + 1
    print(f"data/pages.json: {len(rows)} pages", by)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
