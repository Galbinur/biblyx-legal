#!/usr/bin/env python3
"""Switch every page of biblyx.com between the plain Google tag and the consent version (L9, owner 2026-12-03:
GA4 stays; a simple consent bar + Google's Basic Consent Mode).

    python3 tools/consent.py check     how many pages carry which version (no change)
    python3 tools/consent.py apply     plain tag -> consent version (run after build.py, before the push)
    python3 tools/consent.py revert    consent version -> plain tag (the rollback)

Basic Consent Mode: before the visitor accepts, no Google script is loaded and no request is sent; consent
defaults are "denied". "Accept" loads gtag.js and grants analytics_storage; "Decline" keeps everything off.
The choice lives in localStorage ("bx-consent"), so it is asked once per browser. assets/consent.js draws the bar.
Only the exact tag block below is swapped, in every tracked or built *.html file; nothing else in a page changes,
so titles, descriptions, canonicals, hreflang and JSON-LD stay byte-identical (site_guard sees only body/head
script changes). Measurement effect: visitors who decline are not counted in GA4 (Basic mode has no modelling),
so GA4 numbers drop; compare trends before/after with Cloudflare and Search Console (plan §5.1).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GA = "G-YLNHMNQKMY"
PLAIN = f"""<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA}');
</script>"""
CONSENT = f"""<!-- Google tag (gtag.js), loaded only after consent (Basic Consent Mode; tools/consent.py) -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('consent', 'default', {{'ad_storage': 'denied', 'ad_user_data': 'denied', 'ad_personalization': 'denied', 'analytics_storage': 'denied'}});
  window.bxLoadGA = function () {{
    if (window.bxGA) return; window.bxGA = 1;
    gtag('consent', 'update', {{'analytics_storage': 'granted'}});
    var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id={GA}';
    document.head.appendChild(s); gtag('js', new Date()); gtag('config', '{GA}');
  }};
  try {{ if (localStorage.getItem('bx-consent') === 'y') window.bxLoadGA(); }} catch (e) {{}}
</script>
<script defer src="/assets/consent.js"></script>"""


def pages():
    root = Path(sys.argv[sys.argv.index("--root") + 1]).resolve() if "--root" in sys.argv else ROOT
    skip = {"tools", "guides", "data", "__pycache__", ".git", "node_modules"}
    return [p for p in root.rglob("*.html") if p.relative_to(root).parts[0] not in skip]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    counts = {"plain": 0, "consent": 0, "none": 0}
    changed = 0
    for p in pages():
        t = p.read_text(encoding="utf-8")
        kind = "consent" if CONSENT in t else "plain" if PLAIN in t else "none"
        counts[kind] += 1
        if mode == "apply" and kind == "plain":
            p.write_text(t.replace(PLAIN, CONSENT, 1), encoding="utf-8"); changed += 1
        elif mode == "revert" and kind == "consent":
            p.write_text(t.replace(CONSENT, PLAIN, 1), encoding="utf-8"); changed += 1
    print(f"pages: {counts}; changed: {changed}")
    if mode == "check" and counts["plain"] and counts["consent"]:
        print("WARNING: mixed — some pages have the plain tag, some the consent version")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
