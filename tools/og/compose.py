"""Share images og-image-<lang>.png for languages without a designed file (ja, ko, ar on 2026-12-03).

    node tools/og/text.js <workdir>                 renders the two slogan lines per language (Google Fonts)
    python3 tools/og/compose.py <workdir> <shots>   og-image-tr.png as the base: old slogan repainted with the band colours,
                                                    the new lines placed, the phone screen replaced by <shots>/<lang>-01.png
                                                    (the raw idiom screenshot of the Play frame 1 of 2026-12-02)
Writes <workdir>/og-image-<lang>.png; copy them to the site root."""
import math, sys
import numpy as np
from PIL import Image, ImageDraw
O = sys.argv[1]; SHOTS = sys.argv[2]; SITE = str(__import__("pathlib").Path(__file__).resolve().parents[2])
base = Image.open(f"{SITE}/og-image-tr.png").convert("RGB")
A = np.asarray(base).astype(float)
BG1, BG2 = np.array([37, 95, 80.]), np.array([32, 86, 72.])
def xb(y): return 252.5 - 0.3066 * (y - 288)      # boundary of the darker band
def clean(a):
    # repaint the old slogan area with the two flat band colours (anti-aliased edge)
    for y in range(292, 425):
        for x in range(110, 640):
            cov = min(1, max(0, x + 1 - xb(y + 0.5)))
            a[y, x] = BG1 * (1 - cov) + BG2 * cov
    return a
THETA = 4.0  # degrees, the phone leans right at the top
SW = 273     # screen width in px (perpendicular)
TL = (829.0, 42.5)  # screen's top-left inner corner
def phone(img, shot):
    raw = Image.open(shot).convert("RGB")
    sh = round(SW * raw.height / raw.width)
    scr = raw.resize((SW, sh), Image.LANCZOS)
    # the phone runs past the image's bottom edge: extend the screen so its rounded bottom corners stay out of view
    ext = Image.new("RGB", (SW, sh + 80)); ext.paste(scr, (0, 0))
    ext.paste(scr.crop((0, sh - 1, SW, sh)).resize((SW, 80)), (0, sh)); scr = ext; sh += 80
    mask = Image.new("L", (SW, sh), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, SW - 1, sh - 1), radius=18, fill=255)
    # rotate clockwise by THETA about the top-left corner: use a big canvas
    pad = 80
    canv = Image.new("RGB", (SW + 2 * pad, sh + 2 * pad)); canv.paste(scr, (pad, pad))
    mcan = Image.new("L", canv.size, 0); mcan.paste(mask, (pad, pad))
    c = (pad, pad)  # rotation centre = top-left corner
    r = canv.rotate(-THETA, resample=Image.BICUBIC, center=c)
    rm = mcan.rotate(-THETA, resample=Image.BICUBIC, center=c)
    img.paste(r, (round(TL[0] - pad), round(TL[1] - pad)), rm)
    return img
def text(img, lang, rtl=False):
    l1 = Image.open(f"{O}/{lang}-line1.png"); l2 = Image.open(f"{O}/{lang}-line2.png")
    def tight(im):
        a = np.asarray(im)[:, :, 3]; ys, xs = np.where(a > 20)
        return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    l1, l2 = tight(l1), tight(l2)
    x0 = 122
    if rtl:  # right-align both lines inside the block that starts at x0
        w = max(l1.width, l2.width)
        img.paste(l1, (x0 + w - l1.width, 305), l1); img.paste(l2, (x0 + w - l2.width, 361 + (l1.height - 48 if l1.height > 48 else 0) // 2), l2)
    else:
        img.paste(l1, (x0, 305), l1); img.paste(l2, (x0, 362), l2)
    return img
orig = np.asarray(base).astype(int)
for lang in ("ja", "ko", "ar"):
    img = Image.fromarray(clean(A.copy()).round().astype("uint8"))
    img = phone(img, f"{SHOTS}/{lang}-01.png")
    # put back the original camera hole and the frame pixels around it
    arr = np.asarray(img).copy()
    reg = orig[44:72, 948:992]; dark = (reg < 30).all(2)
    arr[44:72, 948:992][dark] = reg[dark]
    img = Image.fromarray(arr.astype("uint8"))
    img = text(img, lang, rtl=(lang == "ar"))
    img.save(f"{O}/og-image-{lang}.png", optimize=True)
    print(lang, img.size)
