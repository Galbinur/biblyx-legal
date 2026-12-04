#!/usr/bin/env python3
"""Light/dark mode switch for biblyx.com (owner 2026-12-04). Run after build.py and consent.py, like consent.py:

    python3 tools/theme.py apply     add the switch to every page (idempotent)
    python3 tools/theme.py check     count pages with / without it

What it does, per HTML page (the 3 legal pages too, owner 2026-12-04: their text is not touched; the button sits at the
top of the page, since they have no language menu):
- In <head>, right after <meta charset>, a tiny script that sets <html data-theme="light|dark"> from the visitor's
  saved choice before any CSS is applied (so the page never flashes the other theme), plus the switch's own CSS.
  With no saved choice nothing is set and the page follows the system setting, as before.
- Next to the language menu, a sun/moon button. A click flips the theme and saves it (localStorage "bx-theme",
  a display preference only, never sent anywhere).
- Inline <style> blocks (the hand-made home pages): the dark colour block
  "@media (prefers-color-scheme: dark){ :root{...} }" becomes
  "...{ :root:not([data-theme="light"]){...} } :root[data-theme="dark"]{...}". Colours are unchanged.
assets/guide.css and assets/consent.js carry the same rule written by hand.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEGAL = {"privacy-policy.html", "terms.html", "account-deletion.html"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", "tools"}
MARK = 'id="bx-theme"'

LABEL = {"en": "Light or dark mode", "tr": "Açık veya koyu mod", "az": "Açıq və ya qaranlıq rejim",
         "de": "Heller oder dunkler Modus", "es": "Modo claro u oscuro", "fr": "Mode clair ou sombre",
         "it": "Modalità chiara o scura", "pt": "Modo claro ou escuro", "ru": "Светлая или тёмная тема",
         "pl": "Tryb jasny lub ciemny", "ja": "ライト／ダークモード", "ko": "라이트/다크 모드", "ar": "الوضع الفاتح أو الداكن"}

HEAD = ('<script id="bx-theme">(function(){var d=document.documentElement,k="bx-theme";'
        'try{var t=localStorage.getItem(k);if(t==="dark"||t==="light")d.setAttribute("data-theme",t)}catch(e){}'
        'document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".theme-toggle");if(!b)return;'
        'var c=d.getAttribute("data-theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"),'
        'n=c==="dark"?"light":"dark";d.setAttribute("data-theme",n);try{localStorage.setItem(k,n)}catch(e){}})})();</script>\n'
        '<style id="bx-theme-css">:root{color-scheme:light}:root[data-theme="dark"]{color-scheme:dark}'
        '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark}}'
        '.nav-tools{display:flex;align-items:center;gap:8px}'
        '.theme-toggle{display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;padding:0;'
        'border:1px solid var(--rule);border-radius:999px;background:transparent;color:var(--dim);cursor:pointer;flex-shrink:0}'
        '.theme-toggle:hover,.theme-toggle:focus-visible{color:var(--ink);border-color:var(--gold,var(--accent,currentColor))}'
        '.theme-corner{float:right;margin:0 0 12px 12px}'
        '.theme-toggle svg{width:17px;height:17px}.theme-toggle .i-sun{display:none}'
        ':root[data-theme="dark"] .theme-toggle .i-sun{display:block}:root[data-theme="dark"] .theme-toggle .i-moon{display:none}'
        '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .theme-toggle .i-sun{display:block}'
        ':root:not([data-theme="light"]) .theme-toggle .i-moon{display:none}}</style>\n')

SUN = ('<svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">'
       '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4L6 18M18 6l1.4-1.4"/></svg>')
MOON = ('<svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>')

DARK_BLOCK = re.compile(r'@media \(prefers-color-scheme: dark\)\{\s*:root\{([^{}]*)\}\s*\}')


def page_lang(t: str) -> str:
    m = re.search(r'<html[^>]*\blang="([a-z]{2})', t)
    return m.group(1) if m and m.group(1) in LABEL else "en"


def apply(t: str) -> str:
    if MARK in t:
        return t
    t = re.sub(r'(<meta charset="[^"]*">\n?)', lambda m: m.group(1) + HEAD, t, count=1)
    label = LABEL[page_lang(t)]
    btn = f'<button class="theme-toggle" type="button" aria-label="{label}" title="{label}">{MOON}{SUN}</button>'
    if '<select class="lang-switch"' in t:
        t = re.sub(r'(<select class="lang-switch".*?</select>)', lambda m: f'<div class="nav-tools">{btn}{m.group(1)}</div>', t, count=1, flags=re.S)
    else:  # the legal pages: no language menu; the button goes to the top right of the page column
        t = t.replace('<div class="wrap">', '<div class="wrap">\n' + btn.replace('class="theme-toggle"', 'class="theme-toggle theme-corner"'), 1)
    t = DARK_BLOCK.sub(lambda m: '@media (prefers-color-scheme: dark){\n    :root:not([data-theme="light"]){' + m.group(1)
                       + '}\n  }\n  :root[data-theme="dark"]{' + m.group(1) + '}', t)
    return t


def pages():
    for p in sorted(ROOT.rglob("*.html")):
        if SKIP_DIRS & set(p.relative_to(ROOT).parts):
            continue
        yield p


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    have = missing = changed = nobtn = 0
    for p in pages():
        t = p.read_text(encoding="utf-8")
        if mode == "apply":
            n = apply(t)
            if n != t:
                p.write_text(n, encoding="utf-8")
                changed += 1
            t = n
        if MARK in t:
            have += 1
            nobtn += 'class="theme-toggle"' not in t
        else:
            missing += 1
    print(f"pages with the switch: {have}, without: {missing}, changed now: {changed}, without a button (no language menu): {nobtn}")


if __name__ == "__main__":
    main()
