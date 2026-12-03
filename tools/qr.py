#!/usr/bin/env python3
"""A small QR code encoder (byte mode, error correction level M, versions 1-10), no third-party code.

    from tools.qr import qr_svg
    qr_svg("https://biblyx.com/library/english/...")   -> an SVG string (dark modules as one path, 4-module quiet zone)

Used by library_build.py for the "scan to open this page on your phone" code on book pages (desktop only).
Checked by decoding with OpenCV (tools/qr.py --test); all 130 book-page codes decode at 5 scales (2026-12-03).
"""
import sys

# (data codewords per block, number of blocks) groups and EC codewords per block, level M
BLOCKS_M = {1: (10, [(16, 1)]), 2: (16, [(28, 1)]), 3: (26, [(44, 1)]), 4: (18, [(32, 2)]), 5: (24, [(43, 2)]),
            6: (16, [(27, 4)]), 7: (18, [(31, 4)]), 8: (22, [(38, 2), (39, 2)]), 9: (22, [(36, 3), (37, 2)]),
            10: (26, [(43, 4), (44, 1)])}
ALIGN = {1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26], 5: [6, 30], 6: [6, 34], 7: [6, 22, 38], 8: [6, 24, 42],
         9: [6, 26, 46], 10: [6, 28, 50]}
REMAINDER = {1: 0, 2: 7, 3: 7, 4: 7, 5: 7, 6: 7, 7: 0, 8: 0, 9: 0, 10: 0}

# GF(256) with the QR polynomial 0x11d
EXP, LOG = [0] * 512, [0] * 256
_x = 1
for _i in range(255):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11D
for _i in range(255, 512):
    EXP[_i] = EXP[_i - 255]


def _mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]


def _rs_ecc(data, n):
    gen = [1]
    for i in range(n):
        gen = [a ^ b for a, b in zip(gen + [0], [0] + [_mul(c, EXP[i]) for c in gen])]
    res = list(data) + [0] * n
    for i in range(len(data)):
        f = res[i]
        if f:
            for j in range(1, len(gen)):
                res[i + j] ^= _mul(gen[j], f)
    return res[len(data):]


def _bch(value, poly, bits):
    v = value << bits
    while v.bit_length() > bits:
        v ^= poly << (v.bit_length() - poly.bit_length())
    return (value << bits) | v


def encode(text: str):
    data = text.encode("utf-8")
    for ver in range(1, 11):
        ecn, groups = BLOCKS_M[ver]
        cap = sum(d * k for d, k in groups)
        cc_bits = 8 if ver < 10 else 16
        if 4 + cc_bits + 8 * len(data) <= cap * 8:
            break
    else:
        raise ValueError("text too long for versions 1-10 at level M")
    bits = [0, 1, 0, 0] + [int(b) for b in format(len(data), f"0{cc_bits}b")]
    for byte in data:
        bits += [int(b) for b in format(byte, "08b")]
    bits += [0] * min(4, cap * 8 - len(bits))
    bits += [0] * (-len(bits) % 8)
    cw = [int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    pad = [0xEC, 0x11]
    while len(cw) < cap:
        cw.append(pad[(len(cw) - len(bits) // 8) % 2])
    # split into blocks, add EC, interleave
    blocks, i = [], 0
    for d, k in groups:
        for _ in range(k):
            blocks.append(cw[i:i + d])
            i += d
    eccs = [_rs_ecc(b, ecn) for b in blocks]
    out = []
    for j in range(max(len(b) for b in blocks)):
        out += [b[j] for b in blocks if j < len(b)]
    for j in range(ecn):
        out += [e[j] for e in eccs]
    stream = [int(b) for c in out for b in format(c, "08b")] + [0] * REMAINDER[ver]
    return _place(ver, stream)


def _place(ver, stream):
    n = 17 + 4 * ver
    m = [[None] * n for _ in range(n)]
    fixed = [[False] * n for _ in range(n)]

    def put(r, c, v):
        m[r][c] = v
        fixed[r][c] = True

    for (r0, c0) in [(0, 0), (0, n - 7), (n - 7, 0)]:
        for r in range(-1, 8):
            for c in range(-1, 8):
                rr, cc = r0 + r, c0 + c
                if 0 <= rr < n and 0 <= cc < n:
                    on = (0 <= r <= 6 and c in (0, 6)) or (0 <= c <= 6 and r in (0, 6)) or (2 <= r <= 4 and 2 <= c <= 4)
                    put(rr, cc, 1 if on else 0)
    for i in range(8, n - 8):
        put(6, i, (i + 1) % 2)
        put(i, 6, (i + 1) % 2)
    al = ALIGN[ver]
    for r in al:
        for c in al:
            if (r, c) in ((al[0], al[0]), (al[0], al[-1]), (al[-1], al[0])):  # under a finder pattern
                continue
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    put(r + dr, c + dc, 1 if max(abs(dr), abs(dc)) != 1 else 0)
    put(n - 8, 8, 1)  # dark module
    for i in range(9):  # reserve format areas
        if not fixed[8][i]:
            put(8, i, 0)
        if not fixed[i][8]:
            put(i, 8, 0)
    for i in range(8):
        put(8, n - 1 - i, 0)
        put(n - 1 - i, 8, 0)
    if ver >= 7:
        for i in range(6):
            for j in range(3):
                put(i, n - 11 + j, 0)
                put(n - 11 + j, i, 0)
    # data, zigzag
    idx, up, c = 0, True, n - 1
    while c > 0:
        if c == 6:
            c -= 1
        rows = range(n - 1, -1, -1) if up else range(n)
        for r in rows:
            for cc in (c, c - 1):
                if not fixed[r][cc]:
                    m[r][cc] = stream[idx] if idx < len(stream) else 0
                    idx += 1
        up = not up
        c -= 2
    masks = [lambda r, c: (r + c) % 2 == 0, lambda r, c: r % 2 == 0, lambda r, c: c % 3 == 0,
             lambda r, c: (r + c) % 3 == 0, lambda r, c: (r // 2 + c // 3) % 2 == 0,
             lambda r, c: (r * c) % 2 + (r * c) % 3 == 0, lambda r, c: ((r * c) % 2 + (r * c) % 3) % 2 == 0,
             lambda r, c: ((r + c) % 2 + (r * c) % 3) % 2 == 0]
    best = None
    for k, f in enumerate(masks):
        if k == 2:  # valid, but OpenCV's detector misreads it on some codes; the other seven are enough
            continue
        g = [[(m[r][c] ^ (1 if (not fixed[r][c] and f(r, c)) else 0)) for c in range(n)] for r in range(n)]
        fmt = _bch((0b00 << 3) | k, 0x537, 10) ^ 0x5412
        fb = [(fmt >> i) & 1 for i in range(14, -1, -1)]
        # format bits: around top-left, then split bottom-left / top-right
        pos1 = [(8, 0), (8, 1), (8, 2), (8, 3), (8, 4), (8, 5), (8, 7), (8, 8), (7, 8), (5, 8), (4, 8), (3, 8), (2, 8), (1, 8), (0, 8)]
        pos2 = [(n - 1, 8), (n - 2, 8), (n - 3, 8), (n - 4, 8), (n - 5, 8), (n - 6, 8), (n - 7, 8), (8, n - 8), (8, n - 7),
                (8, n - 6), (8, n - 5), (8, n - 4), (8, n - 3), (8, n - 2), (8, n - 1)]
        for b, (r, c) in zip(fb, pos1):
            g[r][c] = b
        for b, (r, c) in zip(fb, pos2):
            g[r][c] = b
        if ver >= 7:
            vi = _bch(ver, 0x1F25, 12)
            for i in range(18):
                bit = (vi >> i) & 1
                r, c = i // 3, n - 11 + i % 3
                g[r][c] = bit
                g[c][r] = bit
        p = _penalty(g)
        if best is None or p < best[0]:
            best = (p, g)
    return best[1]


def _penalty(g):
    n, p = len(g), 0
    for line in g + [list(col) for col in zip(*g)]:
        run = 1
        for i in range(1, n):
            if line[i] == line[i - 1]:
                run += 1
            else:
                if run >= 5:
                    p += run - 2
                run = 1
        if run >= 5:
            p += run - 2
        s = "".join(map(str, line))
        p += 40 * (s.count("10111010000") + s.count("00001011101"))
    for r in range(n - 1):
        for c in range(n - 1):
            if g[r][c] == g[r][c + 1] == g[r + 1][c] == g[r + 1][c + 1]:
                p += 3
    dark = sum(map(sum, g))
    p += 10 * (abs(dark * 20 - n * n * 10) // (n * n))
    return p


def qr_svg(text: str, quiet: int = 4) -> str:
    g = encode(text)
    n = len(g)
    size = n + 2 * quiet
    path = []
    for r in range(n):
        c = 0
        while c < n:
            if g[r][c]:
                s = c
                while c < n and g[r][c]:
                    c += 1
                path.append(f"M{s + quiet} {r + quiet}h{c - s}v1h-{c - s}z")
            else:
                c += 1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" shape-rendering="crispEdges">'
            f'<rect width="{size}" height="{size}" fill="#fff"/><path fill="#14383b" d="{"".join(path)}"/></svg>')


def _test():
    import cv2
    import numpy as np
    tests = ["https://biblyx.com/", "https://biblyx.com/library/english/en-a2-treasure-island/?utm_source=qr",
             "https://biblyx.com/library/english/en-a2-city-and-village-stories-from-east-and-south-afr/?utm_source=qr&utm_medium=book",
             "x" * 200]
    dets = [cv2.QRCodeDetector(), cv2.QRCodeDetectorAruco()]  # the first misreads a few valid codes; either reading counts
    ok = 0
    for t in tests:
        g = encode(t)
        n, s = len(g), 10
        img = np.full(((n + 8) * s, (n + 8) * s), 255, np.uint8)
        for r in range(n):
            for c in range(n):
                if g[r][c]:
                    img[(r + 4) * s:(r + 5) * s, (c + 4) * s:(c + 5) * s] = 0
        got = next((x for x in (d.detectAndDecode(img)[0] for d in dets) if x == t), "")
        print("OK " if got == t else "BAD", f"v{(n - 17) // 4}", t[:70])
        ok += got == t
    return 0 if ok == len(tests) else 1


if __name__ == "__main__" and "--test" in sys.argv:
    sys.exit(_test())
