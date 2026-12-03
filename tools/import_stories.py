#!/usr/bin/env python3
"""Adds the app's starter stories to the site as English-interface story collections (work line X4).

    python3 tools/import_stories.py <drafts.json> <story-inputs dir> <biblyx-audio dir> <app covers dir>

drafts.json: a list of {"app_id", "slug", "story": {...}, "en": {...}} (title, author, year, level, licence,
source, glosses, questions; the English page's title, description, intro and gloss meanings), checked by hand.
Story inputs: <app_id>.json with "paragraphs" = the narrated text (timing.json "text" without its title line), so
paragraph i on the page is paragraph i of the narration and tools/audio_cues.py can time it.
Writes stories-<lang>/<slug>/story.json and en.json, stories-<lang>/library.json (order + the English collection
texts, made from the levels the stories really have), assets/stories/<slug>.jpg (240x360, from the app cover).
Collections for pt, pl, tr and az live inside the e-library shelf (/library/<language>/<slug>/, "in_library") and
are built only with build.py --library. New collections stay off the home page ("home": "no") until the navigation
is decided. Re-running replaces the files it wrote; it never touches stories/ or stories-de/ texts.
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]
NAME = {"es": "Spanish", "fr": "French", "it": "Italian", "ja": "Japanese", "ko": "Korean", "ru": "Russian",
        "zh": "Chinese", "ar": "Arabic", "pt": "Portuguese", "pl": "Polish", "tr": "Turkish", "az": "Azerbaijani"}
IN_LIBRARY = {"pt", "pl", "tr", "az"}
WRITTEN_FOR_BIBLYX = {"tr_vapurdaki_marti", "az_bulaq_bashinda"}  # original stories, not retellings (app docs/known-issues.md)
POS = {"adj": "adjective", "adv": "adverb", "pron": "pronoun", "prep": "preposition", "conj": "conjunction",
       "interj": "interjection"}
POS_LABELS = {"noun": "noun", "verb": "verb", "adjective": "adjective", "adverb": "adverb", "phrase": "phrase",
              "phrasal verb": "phrasal verb", "idiom": "idiom", "pronoun": "pronoun", "preposition": "preposition",
              "conjunction": "conjunction", "interjection": "interjection"}


def band_range(levels):
    found = sorted({m for lv in levels for m in re.findall(r"[ABC][12]", lv)}, key=LEVELS.index)
    return (found[0], found[-1]) if found else ("A1", "B2")


def collection_texts(src, levels, n, minutes):
    L = NAME[src]
    lo, hi = band_range(levels)
    rng = lo if lo == hi else f"{lo}–{hi}"
    beginners = LEVELS.index(lo) <= 1
    if src in IN_LIBRARY:
        path = f"library/{L.lower()}"
    else:
        path = f"{L.lower()}-short-stories"
    title = (f"{L} short stories for beginners, with English meanings" if beginners
             else f"{L} short stories with English meanings ({rng})")
    if len(title) > 60:
        title = f"{L} short stories for beginners, with audio" if beginners else f"{L} short stories with audio ({rng})"
    return {
        "path": path, "home": "no", **({"in_library": "yes"} if src in IN_LIBRARY else {}),
        "title": title,
        "h1": f"{L} short stories with English meanings",
        "crumb": f"{L} stories",
        "description": (f"{n} {L} short stories, complete and free ({rng}): tap an underlined word for its English "
                        f"meaning, check yourself with questions, listen to the narration."),
        "intro": (f"Short stories in {L}, complete and free to read here: {n} texts at level {rng}, about {minutes} "
                  f"minutes of reading in all. Underlined words open a short meaning in English, each story ends "
                  f"with its word list and a few questions, and every story has a natural-voice narration you can "
                  f"play while you read."),
        "howto": ("<b>How to read:</b> tap an underlined word to see what it means in English here. Read each "
                  "paragraph through first and look words up only when they stop you."),
        "toggle": "", "show_all": "", "minutes": "{n} min read", "words": "{n} words", "pd": "Public domain",
        "vocab": "Words from this story", "cols": ["Word", "Meaning", "Level"], "shelf": f"More {L} stories",
        "source": "Text: {link}, public domain.",
        "mid": ("<b>Read your own books the same way.</b> In Biblyx you open an EPUB, PDF or TXT book and tap any "
                "word for its meaning in the sentence; saved words become flashcards."),
        "cta_line": "{slogan}. Biblyx is free on Android and iPhone, with no ads.",
        "read": "Read", "pos": POS_LABELS, "level_head": "Level {lv}", "retold": f"retold in simple {L}",
        "free": "Free", "source_own": "Text: our own retelling of the traditional story.",
        "source_written": "Text: written for Biblyx.", "written": "written for Biblyx",
        "app_h": "This story is waiting for you in the Biblyx app",
        "app_points": ["Tap any word: you get its meaning in this sentence, in your language",
                       "Save the words you don't know and review them as flashcards",
                       "Listen to it in a natural voice, with the part being read highlighted",
                       "50 short stories in 14 languages, plus your own EPUB, PDF and TXT books"],
        "app_how": "In the app: tap + and choose “Starter stories”.",
        "app_shot_alt": "Starter stories in the Biblyx app", "listen": "Listen to the story",
        "listen_note": "A natural voice reads it; the paragraph being read is highlighted.",
        "questions": "Check your understanding", "answer": "Show answer", "print": "Print or save as PDF",
        "speed": "Speed", "popular": f"Popular {L} stories", "in_src": f"in {L}", "answers": "Answers",
        "print_line": "Listen to this story in the Biblyx app",
    }


def check_glosses(slug, paras, glosses, src="en"):
    """Same matching rule as build.py gloss_spans: whole words, except in ja, zh and ko."""
    bad = []
    for g in glosses:
        p, t, nth = g["p"], g["text"], g.get("nth", 1)
        if 0 <= p < len(paras):
            pat = re.escape(t) if src in ("ja", "zh", "ko") else r"(?<![^\W\d_])" + re.escape(t) + r"(?![^\W\d_])"
            found = len(re.findall(pat, paras[p]))
        if not 0 <= p < len(paras) or found < nth:
            bad.append(f"{slug}: gloss {t!r} not found {nth}x in paragraph {p}")
    return bad


def main():
    drafts, inputs, audio, covers = map(Path, sys.argv[1:5])
    items = json.loads(drafts.read_text(encoding="utf-8"))
    by_src, problems = {}, []
    for d in items:
        inp = json.loads((inputs / f"{d['app_id']}.json").read_text(encoding="utf-8"))
        src, slug = inp["lang"], d["slug"]
        paras = inp["paragraphs"]
        st = dict(d["story"])
        for g in st["glosses"]:
            g["pos"] = POS.get(g["pos"], g["pos"])
            g.setdefault("nth", 1)
        problems += check_glosses(slug, paras, st["glosses"], src)
        if len(d["en"]["glosses"]) != len(st["glosses"]):
            problems.append(f"{slug}: {len(st['glosses'])} glosses but {len(d['en']['glosses'])} English meanings")
        # minutes: the app's reading time when the draft has it, else the narration's length
        words = len(re.findall(r"\w", " ".join(paras))) // 2 if src in ("ja", "zh") else len(" ".join(paras).split())
        story = {"title": st["title"], "author": st["author"], "year": st.get("year"), "level": st["level"],
                 **({"license": "own"} if st.get("license") == "own" else {}),
                 "minutes": st.get("minutes") or max(1, round(inp["audio_minutes"])), "words": words, "cover": f"/assets/stories/{slug}.jpg",
                 **({"source": st["source"], "source_name": st["source_name"]} if st.get("license") != "own" else {}),
                 **({"written_for_biblyx": True} if d["app_id"] in WRITTEN_FOR_BIBLYX else {}),
                 "narration": f"{src}/{d['app_id']}", "paragraphs": paras,
                 "glosses": st["glosses"], "questions": st["questions"]}
        out = ROOT / f"stories-{src}" / slug
        out.mkdir(parents=True, exist_ok=True)
        (out / "story.json").write_text(json.dumps(story, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        en = {k: d["en"][k] for k in ("path", "local_title", "title", "description", "intro")}
        en["glosses"] = [{k: v for k, v in g.items() if k in ("m", "note") and v} for g in d["en"]["glosses"]]
        (out / "en.json").write_text(json.dumps(en, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        cov = ROOT / "assets" / "stories" / f"{slug}.jpg"
        im = Image.open(covers / f"{d['app_id']}.webp").convert("RGB")
        im = im.resize((240, 360), Image.LANCZOS)
        im.save(cov, "JPEG", quality=84, optimize=True, progressive=True)
        by_src.setdefault(src, []).append((story, slug))
    for src, lst in by_src.items():
        lst.sort(key=lambda x: (LEVELS.index(band_range([x[0]["level"]])[0]), x[0]["minutes"]))
        lib = {"order": [slug for _, slug in lst],
               "en": collection_texts(src, [s["level"] for s, _ in lst], len(lst), sum(s["minutes"] for s, _ in lst))}
        (ROOT / f"stories-{src}" / "library.json").write_text(json.dumps(lib, ensure_ascii=False, indent=1) + "\n",
                                                             encoding="utf-8")
    print(f"{sum(len(v) for v in by_src.values())} stories in {len(by_src)} collections")
    for p in problems:
        print("  problem:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
