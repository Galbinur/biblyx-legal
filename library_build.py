"""The e-library pages of biblyx.com: /library/, one shelf per book language, one page per book.

Called from build.py only with `--library` (work line X1, docs/seo/execution-plan-2026-12-03.md in dil-okuma-app), so a
normal build leaves the 174 existing pages byte-for-byte unchanged. Data comes from library/ (written by the e-library's
export_site.py, work line X2): books/<id>.json, index.json, descriptions/<id>.json, ui/<lang>.json.

Rules kept here:
- every interface string comes from library/ui/<lang>.json (English today; another file = another interface language);
- a book page is indexable only when it is complete (description, excerpt, EPUB, credits); otherwise noindex,follow;
- titles never carry "books for beginners" (the guides own that search line) and never the slogan;
- no page here touches the existing pages; the menu item (build.py MENU, mtabs) appears only with --library.
"""
import json
import re
from pathlib import Path

from tools.qr import qr_svg

ROOT = Path(__file__).resolve().parent
LIB = ROOT / "library"
LANGUAGE = {"en": "English", "fr": "French", "es": "Spanish", "de": "German", "it": "Italian", "pt": "Portuguese",
            "ru": "Russian", "pl": "Polish", "ja": "Japanese", "ko": "Korean", "zh": "Chinese", "ar": "Arabic",
            "tr": "Turkish", "az": "Azerbaijani"}
LEVELS = ["A1", "A2", "B1", "B2", "C1"]
CSS = "/assets/library.css"


def load(ui_lang="en"):
    ui = json.loads((LIB / "ui" / f"{ui_lang}.json").read_text(encoding="utf-8"))
    idx = json.loads((LIB / "index.json").read_text(encoding="utf-8"))["books"]
    books = {}
    for b in idx:
        rec = json.loads((LIB / "books" / f"{b['id']}.json").read_text(encoding="utf-8"))
        d = LIB / "descriptions" / f"{b['id']}.json"
        rec["description"] = json.loads(d.read_text(encoding="utf-8")) if d.exists() else None
        books[b["id"]] = rec
    return ui, books


def fit(options, limit=60):
    """The first candidate title that fits the limit."""
    for t in options:
        if len(t) <= limit:
            return t
    return options[-1][:limit].rstrip()


def complete(b) -> bool:
    d = (b.get("description") or {}).get("en", "")
    return bool(len(d.split()) >= 80 and b["excerpt"]["paragraphs"] and b["epub"]["url"] and b["about_html"])


def DB(lc):
    """Description length bounds the build lint uses for a page language (wide scripts show fewer characters)."""
    return {"ja": (70, 125), "zh": (70, 125), "ko": (80, 155)}.get(lc, (110, 165))


def pick(options, lo=110, hi=165):
    """The first candidate description whose length is in [lo, hi]; else the first one under hi; else the last."""
    for d in options:
        if lo <= len(d) <= hi:
            return d
    return next((d for d in options if len(d) <= hi), options[-1])


def minutes(sec) -> int:
    return max(1, round(sec / 60))


def run(B, emit, warnings, ui_lang="en"):
    """B is build.py's module (page_shell, esc, rel, store_badges, play_link, check_html, SITE)."""
    ui, books = load(ui_lang)
    esc, rel, SITE = B.esc, B.rel, B.SITE
    # B10 legal notice (owner-approved text only): ui["legal_notice"] = [heading, text]. Absent = nothing is shown, so the
    # notice goes live only together with the approved wording (docs/seo/legal-drafts-website-library-2026-12-03.md §3).
    def mk_notice(ln):
        return (f'<aside class="lib-notice"><p><strong>{esc(ln[0])}</strong> '
                + esc(ln[1]).replace("support@biblyx.com", '<a href="mailto:support@biblyx.com">support@biblyx.com</a>')
                + '</p></aside>') if ln else ""
    notice = mk_notice(ui.get("legal_notice"))
    by_lang = {}
    for b in books.values():
        by_lang.setdefault(b["lang"], []).append(b)
    for l in by_lang:
        by_lang[l].sort(key=lambda b: (LEVELS.index(b["level"]), b["title"]))
    # the app's starter stories with an English page (build.py story collections): shown on their language's shelf;
    # tr and az have stories but no e-books, so their shelves promise stories only
    stories_by = {}
    for src, (libs, sts) in B.CTX["colls"].items():
        if src == "en" or "en" not in libs:
            continue
        for st in sts.values():
            if "en" in st["langs"]:
                stories_by.setdefault(src, []).append(st)
    hub_of = {src: (None if libs["en"].get("in_library") else f"/{libs['en']['path']}/")
              for src, (libs, _) in B.CTX["colls"].items() if src != "en" and "en" in libs}
    shelf_langs = [l for l in LANGUAGE if l in by_lang or l in stories_by]
    slug_of = {l: (by_lang[l][0]["lang_slug"] if l in by_lang else LANGUAGE[l].lower()) for l in shelf_langs}

    def story_card(st):
        lv = re.findall(r"[ABC][12]", st["level"])[0]
        return (f'<a class="book-card" href="{rel(B.story_url("en", st))}" data-lang="{st["src"]}" data-level="{lv}" data-audio="1">'
                f'<img src="{st["cover"]}" alt="" width="120" height="180" loading="lazy">'
                f'<span class="bc-title" lang="{st["src"]}">{esc(st["title"])}</span>'
                f'<span class="bc-author">{esc(st["langs"]["en"]["local_title"])}</span>'
                f'<span class="chips"><span class="chip level">{esc(st["level"])}</span>'
                f'<span class="chip audio">{esc(ui["story_audio_label"])}</span></span></a>')
    hub_url = f"{SITE}/library/"
    pages, sitemap = [], []

    def shell(title, description, url, main, ld, robots=None, scripts='<script defer src="/assets/library.js"></script>'):
        page = B.page_shell("en", title=title, description=description, url=url, alternates={"en": url}, og_type="website",
                            image="/og-image.png", ld=ld, main=main, scripts=scripts)
        page = page.replace('<link rel="stylesheet" href="/assets/guide.css">',
                            f'<link rel="stylesheet" href="/assets/guide.css">\n<link rel="stylesheet" href="{CSS}">', 1)
        if robots:
            page = page.replace("<meta name=\"description\"", f'<meta name="robots" content="{robots}">\n<meta name="description"', 1)
        return page

    def crumbs(items):
        parts = [f'<a href="/">Biblyx</a>']
        for name, url in items:
            parts.append(f'<a href="{rel(url)}">{esc(name)}</a>' if url else esc(name))
        return '<p class="crumbs">' + " › ".join(parts) + "</p>"

    def crumbs_ld(items):
        el = [{"@type": "ListItem", "position": 1, "name": "Biblyx", "item": f"{SITE}/"}]
        for i, (name, url) in enumerate(items, 2):
            el.append({"@type": "ListItem", "position": i, "name": name, **({"item": url} if url else {})})
        return {"@type": "BreadcrumbList", "itemListElement": el}

    def card(b):
        aud = f'<span class="chip audio">{esc(ui["audio_label"])}</span>' if b["audio"] else ""
        return (f'<a class="book-card" href="{b["url"]}" data-lang="{b["lang"]}" data-level="{b["level"]}" data-audio="{int(bool(b["audio"]))}">'
                f'<img src="{b["cover"]}" alt="" width="120" height="180" loading="lazy">'
                f'<span class="bc-title" lang="{b["lang"]}">{esc(b["title"])}</span>'
                f'<span class="bc-author">{esc(b["author"])}</span>'
                f'<span class="chips"><span class="chip level">{b["level"]}</span>{aud}</span></a>')

    # ---------------------------------------------------------------- book pages
    for b in books.values():
        L = LANGUAGE[b["lang"]]
        url = f"{SITE}{b['url']}"
        shelf = f"{SITE}/library/{b['lang_slug']}/"
        short = re.sub(r"\s*\([^)]*\)\s*$", "", b["title"])  # "Contes de Perrault – très faciles (Cendrillon, …)" → without the list
        cands = []
        for name in dict.fromkeys([b["title"], short]):
            t = dict(title=name, level=b["level"], Language=L)
            # learner-first titles (owner 2026-12-04): name, language, level and purpose first; "easy reader" only for
            # Biblyx retellings, "original" for original texts; audiobook only when the book has one; EPUB only as a tail
            k = "book_title_" + ("simplified" if b["kind"] == "simplified" else "original")
            cands += [ui[k + "_audio"].format(**t)] * bool(b["audio"]) + [ui[k].format(**t), ui[k + "_short"].format(**t)]
        for name in dict.fromkeys([b["title"], short]):
            cands += [ui["book_title_level"].format(title=name, level=b["level"]), ui["book_title_level_short"].format(title=name, level=b["level"])]
        title = fit(cands + [short])
        size = ui["chars_label" if b["unit"] == "characters" else "words_label"].format(n=f"{b['words']:,}")
        kind_line = ui["kind_" + b["kind"]].format(Language=L)
        ap = ui["audio_part"] if b["audio"] else ""
        by = ui["by"].format(author=b["author"]) if b["author"] else ""
        description = pick([ui["book_description"].format(title=b["title"], by=by, kind_line=kind_line, level=b["level"], size=size, audio_part=ap),
                            ui["book_description"].format(title=b["title"], by="", kind_line=kind_line, level=b["level"], size=size, audio_part=ap),
                            ui["book_description_short"].format(title=b["title"], kind_line=kind_line, level=b["level"], audio_part=ap),
                            ui["book_description_short"].format(title=short, kind_line=kind_line, level=b["level"], audio_part=ap)])
        meta = [f'<span class="chip level">{esc(ui["level_label"])} {b["level"]}</span>', f'<span class="chip">{esc(size)}</span>',
                f'<span class="chip">{esc(ui["chapters_label"].format(n=len(b["chapters"])))}</span>']
        if b["audio"]:
            meta.append(f'<span class="chip audio">{esc(ui["audio_badge"].format(min=minutes(b["audio"]["duration"])))}</span>')
        sub = ""
        if b["kind"] == "simplified":
            sub = f'<p class="book-sub">{esc(ui["retold"])}{" · " + esc(ui["original_label"]) + f': <bdi lang="{b["lang"]}">' + esc(b["original"]) + "</bdi>" if b.get("original") else ""}</p>'
        note_html = (f'<p class="content-note"><b>{esc(ui["content_note_label"])}:</b> {esc(b["content_note"])}</p>'
                     if b.get("content_note") else "")
        desc_html = "".join(f"<p>{esc(p)}</p>" for p in ((b.get("description") or {}).get("en", "")).split("\n\n") if p.strip())
        ex = b["excerpt"]
        ex_html = "".join(f'<p class="{"verse" if p["kind"] == "verse" else ""}">' + esc(p["text"]).replace("\n", "<br>") + "</p>" for p in ex["paragraphs"])
        mb = f"{b['epub']['bytes'] / 1e6:.1f}"
        # QR code for computers: this page, so the phone opens it and shows its own store badge and the EPUB button
        qr_rel = f"/assets/library/qr/{b['id']}.svg"
        qr_file = ROOT / qr_rel.lstrip("/")
        svg = qr_svg(f"{url}?utm_source=qr")
        if not qr_file.exists() or qr_file.read_text() != svg:
            qr_file.parent.mkdir(parents=True, exist_ok=True)
            qr_file.write_text(svg)
        qr_src = qr_rel
        # tap-to-translate demo in the excerpt (library/demo/<id>.json: words with prepared meanings in 14 languages)
        demo_bar = demo_data = ""
        dfile = LIB / "demo" / f"{b['id']}.json"
        if dfile.exists():
            demo = json.loads(dfile.read_text(encoding="utf-8"))
            paras = [p["text"] for p in ex["paragraphs"]]
            spans = {}  # paragraph index -> [(start, end, word index)]
            for i, w in enumerate(demo["words"]):
                pi = w.get("p", demo.get("p", 0))
                txt = paras[pi] if pi < len(paras) else ""
                pat = re.escape(w["text"]) if b["lang"] in ("ja", "zh", "ko") else r"(?<![^\W\d_])" + re.escape(w["text"]) + r"(?![^\W\d_])"
                ms = list(re.finditer(pat, txt))
                if len(ms) < w.get("nth", 1):
                    warnings.append(f"library:{b['id']}: demo word {w['text']!r} not in excerpt paragraph {pi}")
                    continue
                m = ms[w.get("nth", 1) - 1]
                spans.setdefault(pi, []).append((m.start(), m.end(), i))

            def marked(k, txt):
                out, pos = [], 0
                for st, en, i in sorted(spans.get(k, [])):
                    if st < pos:
                        continue  # two demo words overlap: keep the first
                    out.append(esc(txt[pos:st]) + f'<span class="g" role="button" tabindex="0" data-i="{i}">{esc(txt[st:en])}</span>')
                    pos = en
                out.append(esc(txt[pos:]))
                return "".join(out).replace("\n", "<br>")
            ex_html = "".join(f'<p class="{"verse" if p["kind"] == "verse" else ""}">' + marked(k, p["text"]) + "</p>"
                              for k, p in enumerate(ex["paragraphs"]))
            langs = {**{l: B.LANG_NAMES[l] for l in B.LANG_NAMES}, "zh": "中文"}
            order = ["en", "tr", "az", "de", "es", "fr", "it", "ru", "pl", "pt", "ja", "ko", "zh", "ar"]
            opts = "".join(f'<option value="{l}">{esc(langs[l])}</option>' for l in order if all(l in w["m"] for w in demo["words"]))
            demo_bar = (f'<div class="demo-bar"><span>{esc(ui["demo_hint"])}</span><label>{esc(ui["demo_lang"])} '
                        f'<select id="demo-lang">{opts}</select></label></div>')
            payload = {"lang": b["lang"], "note": ui["demo_note"], "langs": {l: 1 for l in order if all(l in w["m"] for w in demo["words"])},
                       "words": [{"text": w["text"], "level": w["level"], "m": w["m"]} for w in demo["words"]]}
            demo_data = '<script type="application/json" id="demo-data">' + json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c") + "</script>"
        rtl = ' dir="rtl"' if b["lang"] == "ar" else ""
        listen = ""
        if b["audio"]:
            # One player for the whole book, like the story pages (owner 2026-12-04): chapter list, speed, the next
            # chapter starts by itself, and the chapter text opens under the player with the sentence being read
            # highlighted (library/read/<lang>/<id>/chNNN.json, written by tools/read_along.py; same origin, no CORS).
            chs = b["audio"]["chapters"]
            def read_url(c):
                rel = f"library/read/{b['lang']}/{b['id']}/ch{c['n']:03d}.json"
                return "/" + rel if (ROOT / rel).exists() else ""
            rows = "".join(f'<li><button type="button" class="ab-ch" data-i="{k}" data-src="{c["mp3"]}" data-read="{read_url(c)}" '
                           f'data-dur="{c["duration"]}"><span class="ch-title" lang="{b["lang"]}">{esc(c["title"])}</span></button> '
                           f'<span class="ch-min">{minutes(c["duration"])} min</span></li>' for k, c in enumerate(chs))
            m, sec = divmod(int(round(chs[0]["duration"])), 60)
            speeds = "".join(f'<option value="{v}"{" selected" if v == "1" else ""}>{v}×</option>' for v in ("0.75", "1", "1.25"))
            noscript = "".join(f'<li>{esc(c["title"])} <audio controls preload="none" src="{c["mp3"]}"></audio></li>' for c in chs)
            listen = (f'<section class="ab" id="listen"><h2>{esc(ui["listen_head"])}</h2>'
                      f'<div class="listen">'
                      f'<button class="listen-play" id="ab-play" type="button" aria-pressed="false"><span class="ic" aria-hidden="true"></span>{esc(ui["ab_listen"])}</button>'
                      f'<input class="listen-seek" id="ab-seek" type="range" min="0" max="{chs[0]["duration"]}" step="0.1" value="0" aria-label="{esc(ui["ab_listen"])}">'
                      f'<span class="listen-time" id="ab-time">0:00 / {m}:{sec:02d}</span>'
                      f'<label class="listen-speed">{esc(ui["ab_speed"])} <select id="ab-speed">{speeds}</select></label>'
                      f'<p class="listen-note"><span id="ab-now" lang="{b["lang"]}">{esc(chs[0]["title"])}</span> · {esc(ui["listen_note"])}</p>'
                      f'<audio id="ab-audio" preload="none" src="{chs[0]["mp3"]}"></audio></div>'
                      f'<ol class="ab-list">{rows}</ol>'
                      f'<button type="button" class="chip ch-more" hidden>{esc(ui["chapters_all"].format(n=len(chs)))}</button>'
                      f'<div class="ab-read" id="ab-read" lang="{b["lang"]}"{rtl} hidden></div>'
                      f'<button class="listen-follow" id="ab-follow" type="button" hidden><span aria-hidden="true">↓</span> {esc(ui["ab_follow"])}</button>'
                      f'<noscript><ol class="ab-list">{noscript}</ol></noscript></section>')
        toc = "".join(f'<li lang="{b["lang"]}">{esc(c["title"])}</li>' for c in b["chapters"])
        # an audiobook's chapter names are already in the player's list, so "Contents" only for the books without audio
        contents = f'<section><h2>{esc(ui["chapters_head"])}</h2><ol class="toc">{toc}</ol></section>'
        rel_books = [x for x in by_lang[b["lang"]] if x["id"] != b["id"]]
        rel_books.sort(key=lambda x: (abs(LEVELS.index(x["level"]) - LEVELS.index(b["level"])), not x["audio"], x["title"]))
        related = "".join(card(x) for x in rel_books[:6])
        main = f"""<main class="wrap article library-book">
  <article>
    {crumbs([(ui["crumb_library"], hub_url), (L, shelf), (b["title"], None)])}
    <div class="book-head">
      <img class="book-cover" src="{b["cover"]}" alt="{esc(b["title"])}" width="200" height="300" fetchpriority="high">
      <div>
        <h1 lang="{b["lang"]}"{rtl}>{esc(b["title"])}</h1>
        <p class="author">{esc(b["author"])}</p>
        {sub}
        <div class="chips">{"".join(meta)}</div>
        {note_html}
        <p><a class="btn-epub" href="{b["epub"]["url"]}" download data-book="{b["id"]}">{esc(ui["download_epub"])}</a>
           <span class="small epub-size">{esc(ui["epub_size"].format(mb=mb))}</span></p>
        <div class="how">
          <h2>{esc(ui["how_title"])}</h2>
          <p class="small pf-line" data-pf="android">{esc(ui["how_android"])}</p>
          <p class="small pf-line" data-pf="ios">{esc(ui["how_ios"])}</p>
          <p class="small pf-line" data-pf="desktop">{esc(ui["how_desktop"])}</p>
          <div class="pf-qr"><img src="{qr_src}" alt="{esc(ui["how_qr_alt"])}" width="112" height="112" loading="lazy"><p class="small">{esc(ui["how_qr"])}</p></div>
          {B.store_badges("en", B.play_link("library"), 40, page="book", placement="how")}
          <details class="pf-other" hidden><summary>{esc(ui["how_other"])}</summary></details>
        </div>
      </div>
    </div>
    {desc_html}
    <section class="excerpt"><h2>{esc(ui["excerpt_head"])}</h2>
      <h3 lang="{b["lang"]}"{rtl}>{esc(ex["chapter_title"])}</h3>
      {demo_bar}<div class="demo-text" lang="{b["lang"]}"{rtl}>{ex_html}</div>{demo_data}
      <div class="cont"><p class="cont-head">{esc(ui["cont_head"])}</p><p>{esc(ui["cont_text"])}</p>
        <p><a class="btn-epub" href="{b["epub"]["url"]}" download data-book="{b["id"]}">{esc(ui["download_epub"])}</a></p>
        {B.store_badges("en", B.play_link("library"), 40, page="book", placement="excerpt_end")}</div>
    </section>
    {listen}
    {"" if b["audio"] else contents}
    <section class="about-book">{b["about_html"].replace("<h2>About this book</h2>", f"<h2>{esc(ui['about_head'])}</h2>", 1)}</section>
    <section><h2>{esc(ui["related_head"].format(Language=L))}</h2><div class="book-grid">{related}</div></section>
  {notice}</article>
</main>"""
        book_ld = {"@type": "Book", "@id": url, "name": b["title"], "url": url, "inLanguage": b["lang"], "educationalLevel": b["level"],
                   "bookFormat": "https://schema.org/EBook", "isAccessibleForFree": True, "image": f"{SITE}{b['cover']}",
                   "author": [{"@type": "Person", "name": c["name"]} for c in b["creators"] if c["role"] == "author"] or None,
                   "publisher": {"@type": "Organization", "name": "Biblyx", "url": f"{SITE}/"}}
        if b["kind"] == "simplified" and b.get("original"):
            book_ld["isBasedOn"] = {"@type": "Book", "name": b["original"]}
        if b["audio"]:
            book_ld["workExample"] = {"@type": "Audiobook", "name": b["title"], "inLanguage": b["lang"],
                                      "duration": B.iso_duration(b["audio"]["duration"]), "url": url + "#listen"}
        book_ld = {k: v for k, v in book_ld.items() if v is not None}
        ld = [book_ld, crumbs_ld([(ui["crumb_library"], hub_url), (L, shelf), (b["title"], url)])]
        ok = complete(b)
        page = shell(title, description, url, main, ld, robots=None if ok else "noindex,follow",
                     scripts='<script defer src="/assets/library.js"></script>')
        B.check_html(f"library:{b['id']}", page, title, description, warnings)
        if len(page.encode()) > 60_000:
            warnings.append(f"library:{b['id']}: page is {len(page.encode()) // 1000} KB (aim ≤ 45)")
        emit(url, page)
        pages.append((url, ok))
        if ok:
            sitemap.append(url)

    # ---------------------------------------------------------------- collection pages (hub, shelves, audiobooks)
    # English at /library/... and, since 2026-12-04 (owner, option C), the same pages in 12 site languages with their
    # own URLs, titles and descriptions (library/ui/i18n.json: interface, keyword-based titles, slugs). The book pages
    # stay English (their interface follows the visitor in the browser). A shelf is not made in the visitor's own
    # language (no Turkish shelf for Turkish speakers). hreflang links every page to its counterparts.
    I18N = json.loads((LIB / "ui" / "i18n.json").read_text(encoding="utf-8"))
    LCS = ["en"] + [l for l in I18N]
    ab_langs = [l for l in shelf_langs if any(b["audio"] for b in by_lang.get(l, []))]
    n_ab = sum(1 for b in books.values() if b["audio"])

    def hub_u(lc): return f"{SITE}/library/" if lc == "en" else f"{SITE}/{lc}/{I18N[lc]['slugs']['hub']}/"
    def ab_u(lc): return f"{SITE}/library/audiobooks/" if lc == "en" else f"{hub_u(lc)}{I18N[lc]['slugs']['audiobooks']}/"
    def shelf_u(lc, l): return f"{SITE}/library/{slug_of[l]}/" if lc == "en" else f"{hub_u(lc)}{I18N[lc]['slugs']['shelves'][LANGUAGE[l]]}/"
    def shelves_of(lc): return shelf_langs if lc == "en" else [l for l in shelf_langs if l != lc]
    alt = {"hub": {lc: hub_u(lc) for lc in LCS}, "ab": {lc: ab_u(lc) for lc in LCS}}
    # A localized shelf is indexed only when tools/library_ui_i18n.py INDEX_SHELVES lists it (a keyword-map cluster no live
    # page owns, owner 2026-12-04); the others are pages for visitors: noindex,follow, no sitemap, no hreflang. The language
    # menu still offers every language; hreflang links only indexed counterparts.
    def indexed(lc, l): return lc == "en" or LANGUAGE[l] in I18N[lc].get("index_shelves", {})
    menu = {"hub": dict(alt["hub"]), "ab": dict(alt["ab"])}
    for l in shelf_langs:
        menu[l] = {lc: shelf_u(lc, l) for lc in LCS if l in shelves_of(lc)}
        alt[l] = {lc: u for lc, u in menu[l].items() if indexed(lc, l)}
    B.CTX["library_urls"] = {lc: (rel(hub_u(lc)), rel(ab_u(lc))) for lc in LCS}

    def cshell(lc, key, title, description, url, main, ld, robots=None):
        page = B.page_shell(lc, title=title, description=description, url=url, alternates=menu[key], og_type="website",
                            image="/og-image.png" if lc == "en" else f"/og-image-{lc}.png", ld=ld, main=main,
                            scripts='<script defer src="/assets/library.js"></script>', x_default=alt[key]["en"])
        page = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', "", page)
        if robots:
            page = page.replace('<meta name="description"', f'<meta name="robots" content="{robots}">\n<meta name="description"', 1)
        else:
            hl = "".join(f'<link rel="alternate" hreflang="{l}" href="{u}">\n' for l, u in sorted(alt[key].items()))
            page = page.replace('<link rel="icon"', hl + f'<link rel="alternate" hreflang="x-default" href="{alt[key]["en"]}">\n<link rel="icon"', 1)
        return page.replace('<link rel="stylesheet" href="/assets/guide.css">',
                            f'<link rel="stylesheet" href="/assets/guide.css">\n<link rel="stylesheet" href="{CSS}">', 1)

    for lc in LCS:
        U = ui if lc == "en" else {**ui, **I18N[lc]["ui"], **I18N[lc]["seo"]}
        notice = mk_notice(U.get("legal_notice"))  # B10 in the page's language
        names = None if lc == "en" else I18N[lc]["names"]
        def LT(l): return LANGUAGE[l] if names is None else names[LANGUAGE[l]]["t"]
        def LN(l): return LANGUAGE[l] if names is None else names[LANGUAGE[l]]["n"]
        def cap(x): return ("İ" + x[1:]) if lc in ("az", "tr") and x[:1] == "i" else x[:1].upper() + x[1:]
        dash = {"ja": "〜", "ko": "~"}.get(lc, "–")
        home = "/" if lc == "en" else f"/{lc}/"
        rtl = ' dir="rtl"' if lc == "ar" else ""
        HU, AU = hub_u(lc), ab_u(lc)

        def lcrumbs(items):
            parts = [f'<a href="{home}">Biblyx</a>'] + [f'<a href="{rel(u)}">{esc(n)}</a>' if u else esc(n) for n, u in items]
            return '<p class="crumbs">' + " › ".join(parts) + "</p>"

        def lcrumbs_ld(items):
            el = [{"@type": "ListItem", "position": 1, "name": "Biblyx", "item": f"{SITE}{home}"}]
            for i, (n_, u) in enumerate(items, 2):
                el.append({"@type": "ListItem", "position": i, "name": n_, **({"item": u} if u else {})})
            return {"@type": "BreadcrumbList", "itemListElement": el}

        def lcard(b):
            aud = f'<span class="chip audio">{esc(U["audio_label"])}</span>' if b["audio"] else ""
            return (f'<a class="book-card" href="{b["url"]}" data-lang="{b["lang"]}" data-level="{b["level"]}" data-audio="{int(bool(b["audio"]))}">'
                    f'<img src="{b["cover"]}" alt="" width="120" height="180" loading="lazy">'
                    f'<span class="bc-title" lang="{b["lang"]}">{esc(b["title"])}</span>'
                    f'<span class="bc-author">{esc(b["author"])}</span>'
                    f'<span class="chips"><span class="chip level">{b["level"]}</span>{aud}</span></a>')

        def lstory_card(st):
            lv = re.findall(r"[ABC][12]", st["level"])[0]
            return (f'<a class="book-card" href="{rel(B.story_url("en", st))}" data-lang="{st["src"]}" data-level="{lv}" data-audio="1">'
                    f'<img src="{st["cover"]}" alt="" width="120" height="180" loading="lazy">'
                    f'<span class="bc-title" lang="{st["src"]}">{esc(st["title"])}</span>'
                    f'<span class="bc-author">{esc(st["langs"]["en"]["local_title"])}</span>'
                    f'<span class="chips"><span class="chip level">{esc(st["level"])}</span>'
                    f'<span class="chip audio">{esc(U["story_audio_label"])}</span></span></a>')

        # ---- shelves
        for lang in shelves_of(lc):
            bl, sl = by_lang.get(lang, []), stories_by.get(lang, [])
            L, Ln = LT(lang), LN(lang)
            url = shelf_u(lc, lang)
            na = sum(1 for b in bl if b["audio"])
            levels = [lv for lv in LEVELS if any(b["level"] == lv for b in bl)]
            if bl:
                lv_txt = f"{levels[0]}{dash}{levels[-1]}" if len(levels) > 1 else levels[0]
                title = fit([U["shelf_title" if na else "shelf_title_noaudio"].format(Language=L, LanguageC=cap(L), LanguageN=Ln), U["shelf_title_noaudio"].format(Language=L, LanguageC=cap(L), LanguageN=Ln)])
                h1 = U["shelf_h1" if na else "shelf_h1_noaudio"].format(Language=L, LanguageC=cap(L))
                apart = U.get("shelf_audio_part_1", U["shelf_audio_part"]) if na == 1 else U["shelf_audio_part"]
                d = U["shelf_description"].format(n=len(bl), Language=L, LanguageC=cap(L), LanguageN=Ln, levels=lv_txt, audio=apart.format(a=na) if na else "")
                description = pick([d + " " + U["shelf_description_more"], d], *DB(lc))
            else:  # stories only (tr, az): never promise e-books
                lvs = sorted({m for st in sl for m in re.findall(r"[ABC][12]", st["level"])}, key=LEVELS.index)
                lv_txt = f"{lvs[0]}{dash}{lvs[-1]}" if len(lvs) > 1 else lvs[0]
                title = U["shelf_title_stories"].format(Language=L, LanguageC=cap(L), LanguageN=Ln)
                h1 = U["shelf_h1_stories"].format(Language=L, LanguageC=cap(L))
                description = pick([U["shelf_description_stories"].format(n=len(sl), Language=L, LanguageC=cap(L), LanguageN=Ln, levels=lv_txt)], *DB(lc))
            ov = I18N[lc].get("index_shelves", {}).get(LANGUAGE[lang]) if lc != "en" else None
            if ov:
                apart = U.get("shelf_audio_part_1", U["shelf_audio_part"]) if na == 1 else U["shelf_audio_part"]
                fv = dict(n=len(bl), s=len(sl), levels=lv_txt, audio=apart.format(a=na) if na else "")
                title, h1, description = ov["title"], ov["h1"], ov["description"].format(**fv)
            sections = []
            for lv in levels:
                sections.append(f'<h2 id="{lv.lower()}">{esc(U["level_head"].format(lv=lv))}</h2><div class="book-grid">'
                                + "".join(lcard(b) for b in bl if b["level"] == lv) + "</div>")
            if sl:
                more = (f' <a href="{hub_of[lang]}">{esc(U["stories_all"].format(Language=L, LanguageC=cap(L)))}</a>' if hub_of.get(lang) else "")
                sections.append(f'<h2 id="stories">{esc(U["stories_head"].format(Language=L, LanguageC=cap(L)))}</h2><p>{esc(U["stories_intro"])}{more}</p>'
                                '<div class="book-grid">' + "".join(lstory_card(st) for st in sl) + "</div>")
            if na:
                sections.append(f'<h2 id="audiobooks">{esc(U["audiobooks_head"])}</h2><p>{esc(U["audiobooks_intro"])}</p><div class="book-grid">'
                                + "".join(lcard(b) for b in bl if b["audio"]) + "</div>")
            nav = ("".join(f'<a class="chip level" href="#{lv.lower()}">{lv}</a>' for lv in levels)
                   + (f'<a class="chip" href="#stories">{esc(U["stories_nav"])}</a>' if sl else "")
                   + (f'<a class="chip audio" href="#audiobooks">{esc(U["audiobooks_head"])}</a>' if na else ""))
            main = f"""<main class="wrap article library-shelf"{rtl}>
  <article>
    {lcrumbs([(U["crumb_library"], HU), (Ln, None)])}
    <h1>{esc(h1)}</h1>
    <p class="lede">{esc(U["shelf_intro_orig" if not any(b["kind"] == "simplified" for b in bl) else "shelf_intro_easy" if levels[-1] in ("A1", "A2") else "shelf_intro"].format(n=len(bl), Language=L, LanguageC=cap(L)) if bl else U["shelf_intro_stories"].format(n=len(sl), Language=L, LanguageC=cap(L)))}</p>
    <nav class="level-nav">{nav}</nav>
    {"".join(sections)}
  {notice}</article>
</main>"""
            ld = [{"@type": "CollectionPage", "@id": url, "name": title, "description": description, "inLanguage": lc,
                   "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": u} for i, u in enumerate(
                       [f"{SITE}{b['url']}" for b in bl] + [B.story_url("en", st) for st in sl])]}},
                  lcrumbs_ld([(U["crumb_library"], HU), (Ln, url)])]
            page = cshell(lc, lang, title, description, url, main, ld, robots=None if indexed(lc, lang) else "noindex,follow")
            B.check_html(f"library-shelf:{lc}:{lang}", page, title, description, warnings)
            if not bl and re.search(r"\b(e-?books?|EPUB)\b", title + description + h1, re.I):
                warnings.append(f"library-shelf:{lc}:{lang}: a stories-only shelf promises e-books")
            emit(url, page)
            if indexed(lc, lang):
                sitemap.append(url)

        # ---- audiobooks (owner 2026-12-03: one page for all of them)
        def ab_card(b):
            # a ▶ under each card plays chapter 1 right here, in a bar at the bottom of the screen (owner 2026-12-04)
            ch = b["audio"]["chapters"][0]
            return (f'<div class="ab-item"><a class="book-card" href="{b["url"]}" data-lang="{b["lang"]}" data-level="{b["level"]}" data-audio="1">'
                    f'<img src="{b["cover"]}" alt="" width="120" height="180" loading="lazy">'
                    f'<span class="bc-title" lang="{b["lang"]}">{esc(b["title"])}</span>'
                    f'<span class="bc-author">{esc(b["author"])}</span>'
                    f'<span class="chips"><span class="chip level">{b["level"]}</span>'
                    f'<span class="chip audio">{esc(U["ab_minutes"].format(min=minutes(b["audio"]["duration"])))}</span></span></a>'
                    f'<button type="button" class="ab-quick" data-src="{ch["mp3"]}" data-title="{esc(b["title"])}" data-ch="{esc(ch["title"])}" '
                    f'data-lang="{b["lang"]}" data-url="{b["url"]}#listen"><span class="ic" aria-hidden="true"></span>{esc(U["ab_quick"])}</button></div>')
        ab_sections = "".join(
            f'<h2 id="{slug_of[l]}">{esc(U["ab_lang_head"].format(Language=LT(l), LanguageC=cap(LT(l))))}</h2><div class="book-grid">'
            + "".join(ab_card(b) for b in by_lang[l] if b["audio"]) + "</div>" for l in ab_langs)
        ab_nav = "".join(f'<a class="chip level" href="#{slug_of[l]}">{esc(LN(l))}</a>' for l in ab_langs)
        title = U["ab_title"].format(k=len(ab_langs))
        description = U["ab_description"].format(n=n_ab, k=len(ab_langs))
        main = f"""<main class="wrap article library-shelf"{rtl}>
  <article>
    {lcrumbs([(U["crumb_library"], HU), (U["crumb_audiobooks"], None)])}
    <h1>{esc(U["ab_h1"])}</h1>
    <p class="lede">{esc(U["ab_intro"].format(k=len(ab_langs)))}</p>
    <nav class="level-nav">{ab_nav}</nav>
    {ab_sections}
    <div class="ab-bar" id="ab-bar" hidden><button class="listen-play" id="abq-play" type="button" aria-pressed="false" aria-label="{esc(U["ab_quick"])}"><span class="ic" aria-hidden="true"></span></button><span class="ab-bar-text"><b id="abq-title"></b> <span id="abq-ch"></span></span><span class="listen-time" id="abq-time">0:00</span><a id="abq-open" href="#">{esc(U["ab_open"])} →</a><audio id="abq-audio" preload="none"></audio></div>
  {notice}</article>
</main>"""
        ld = [{"@type": "CollectionPage", "@id": AU, "name": title, "description": description, "inLanguage": lc,
               "mainEntity": {"@type": "ItemList", "itemListElement": [
                   {"@type": "ListItem", "position": i + 1, "url": f"{SITE}{b['url']}#listen"}
                   for i, b in enumerate(b for l in ab_langs for b in by_lang[l] if b["audio"])]}},
              lcrumbs_ld([(U["crumb_library"], HU), (U["crumb_audiobooks"], AU)])]
        page = cshell(lc, "ab", title, description, AU, main, ld)
        B.check_html(f"library-audiobooks:{lc}", page, title, description, warnings)
        emit(AU, page)
        sitemap.append(AU)

        # ---- hub
        n, na = len(books), sum(1 for b in books.values() if b["audio"])
        title = U["hub_title"]
        description = U["hub_description"].format(n=n, k=len(by_lang), a=na)
        def shelf_counts(l):
            bl, sl = by_lang.get(l, []), stories_by.get(l, [])
            parts = []
            def cnt(key, k):
                return U.get(key + "_1", U[key]).format(n=k) if k == 1 else U[key].format(n=k)
            nab = sum(1 for b in bl if b["audio"])
            if bl:
                parts.append(cnt("count_books", len(bl)))
            if nab:
                parts.append(cnt("count_audiobooks", nab))
            if sl:
                parts.append(cnt("count_stories", len(sl)))
            return " · ".join(parts)
        def covers(l):
            cs = [x["cover"] for x in by_lang.get(l, [])[:3]] or [st["cover"] for st in stories_by.get(l, [])[:3]]
            return '<span class="sc-covers">' + "".join(f'<img src="{c}" alt="" width="44" height="66" loading="lazy">' for c in cs) + "</span>"
        shelves = "".join(f'<a class="shelf-card" href="{rel(shelf_u(lc, l))}"><span class="sc-lang">{esc(LN(l))}</span>'
                          f'<span class="small">{esc(shelf_counts(l))}</span>{covers(l)}</a>' for l in shelves_of(lc))
        learn = (f'<p class="hub-learn"><b>{esc(U["hub_learning"])}</b>'
                 + "".join(f'<a class="chip level" href="{rel(shelf_u(lc, l))}">{esc(LN(l))}</a>' for l in shelves_of(lc)) + "</p>")
        abl = "" if lc == "en" else f'<p><a class="chip audio" href="{rel(AU)}">{esc(U["crumb_audiobooks"])} →</a></p>'
        main = f"""<main class="wrap article library-hub"{rtl}>
  <article>
    {lcrumbs([(U["crumb_library"], None)])}
    <h1>{esc(U["hub_h1"])}</h1>
    <p class="lede">{esc(U["hub_intro"].format(a=na))}</p>
    {learn}
    <div class="shelf-grid">{shelves}</div>{abl}
  {notice}</article>
</main>"""
        ld = [{"@type": "CollectionPage", "@id": HU, "name": title, "description": description, "inLanguage": lc}, lcrumbs_ld([(U["crumb_library"], HU)])]
        page = cshell(lc, "hub", title, description, HU, main, ld)
        B.check_html(f"library-hub:{lc}", page, title, description, warnings)
        emit(HU, page)
        sitemap.append(HU)
    return {"pages": len(pages) + sum(len(shelves_of(lc)) + 2 for lc in LCS), "books": len(pages), "indexable_books": sum(ok for _, ok in pages), "sitemap": sitemap}


def sitemap_xml(urls, lastmod):
    """lastmod: one date for every URL, or a function url -> date (the page's real change date)."""
    date = lastmod if callable(lastmod) else (lambda u: lastmod)
    body = "\n".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{date(u)}</lastmod>\n  </url>" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n")
