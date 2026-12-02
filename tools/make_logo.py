#!/usr/bin/env python3
"""MPC TRACKER wordmark in the style of the DWNLO logo: 24 px blocks, 7 rows high, slanted
30 px strokes for diagonal letters, an animated purple-pink gradient fill, and a faint outline
copy offset by 10 px behind it."""
import sys

B, H, GAP, SPACE = 24, 168, 24, 72

BITMAPS = {
    "P": ["XXXX.", "X...X", "X...X", "XXXX.", "X....", "X....", "X...."],
    "C": [".XXXX", "X....", "X....", "X....", "X....", "X....", ".XXXX"],
    "T": ["XXXXX", "..X..", "..X..", "..X..", "..X..", "..X..", "..X.."],
    "R": ["XXXX.", "X...X", "X...X", "XXXX.", "X..X.", "X...X", "X...X"],
    "E": ["XXXXX", "X....", "X....", "XXXX.", "X....", "X....", "XXXXX"],
}


def vector(ch, x):
    """(rects, polygons, width) for the slanted letters, built like DWNLO's W and N"""
    if ch == "M":
        return ([(x, 0, 30, H), (x + 130, 0, 30, H)],
                [[(x, 0), (x + 30, 0), (x + 95, 120), (x + 65, 120)],
                 [(x + 65, 120), (x + 95, 120), (x + 160, 0), (x + 130, 0)]], 160)
    if ch == "A":
        return ([(x + 30, 108, 80, 24)],
                [[(x, H), (x + 30, H), (x + 85, 0), (x + 55, 0)],
                 [(x + 55, 0), (x + 85, 0), (x + 140, H), (x + 110, H)]], 140)
    if ch == "K":
        return ([(x, 0, 30, H)],
                [[(x + 30, 66), (x + 100, 0), (x + 130, 0), (x + 30, 102)],
                 [(x + 40, 72), (x + 70, 72), (x + 130, H), (x + 100, H)]], 130)
    raise KeyError(ch)


def bitmap_edges(rows, x):
    """outline segments of the union of filled cells"""
    on = lambda r, c: 0 <= r < 7 and 0 <= c < 5 and rows[r][c] == "X"
    segs = []
    for r in range(7):
        for c in range(5):
            if not on(r, c):
                continue
            X, Y = x + c * B, r * B
            if not on(r - 1, c): segs.append((X, Y, X + B, Y))
            if not on(r + 1, c): segs.append((X, Y + B, X + B, Y + B))
            if not on(r, c - 1): segs.append((X, Y, X, Y + B))
            if not on(r, c + 1): segs.append((X + B, Y, X + B, Y + B))
    return segs


def build(text):
    fill, outline, x = [], [], 0
    for ch in text:
        if ch == " ":
            x += SPACE - GAP
            continue
        if ch in BITMAPS:
            rows, d = BITMAPS[ch], []
            for r in range(7):
                c = 0
                while c < 5:                       # merge runs; one path per letter so no seams show when scaled
                    if rows[r][c] == "X":
                        s = c
                        while c < 5 and rows[r][c] == "X":
                            c += 1
                        d.append(f"M{x + s * B} {r * B}h{(c - s) * B}v{B}h{-(c - s) * B}z")
                    else:
                        c += 1
            fill.append(f'<path d="{"".join(d)}"/>')
            outline += [f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}"/>' for a, b, c, d in bitmap_edges(rows, x)]
            w = 5 * B
        else:
            rects, polys, w = vector(ch, x)
            for rx, ry, rw, rh in rects:
                e = f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}"/>'
                fill.append(e); outline.append(e)
            for p in polys:
                e = '<polygon points="' + " ".join(f"{px},{py}" for px, py in p) + '"/>'
                fill.append(e); outline.append(e)
        x += w + GAP
    return fill, outline, x - GAP


def svg(text, label):
    fill, outline, w = build(text)
    W, Hh = w + 24 + 34, H + 24 + 34
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}" role="img" aria-label="{label}">
<title>{label}</title>
<defs>
<linearGradient id="rainbow" gradientUnits="userSpaceOnUse" x1="24" y1="0" x2="{w + 24}" y2="0" spreadMethod="repeat">
<stop offset="0.0000" stop-color="#7a4dff"/>
<stop offset="0.3333" stop-color="#b14dff"/>
<stop offset="0.6667" stop-color="#e040a0"/>
<stop offset="1.0000" stop-color="#7a4dff"/>
<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{w} 0" dur="8s" repeatCount="indefinite"/>
</linearGradient>
</defs>
<g transform="translate(34,34)" fill="none" stroke="url(#rainbow)" stroke-width="2" stroke-linecap="square" opacity="0.35">
''' + "\n".join(outline) + '''
</g>
<g transform="translate(24,24)" fill="url(#rainbow)">
''' + "\n".join(fill) + '''
</g>
</svg>
'''


if __name__ == "__main__":
    sys.stdout.write(svg("MPC TRACKER", "MPC Tracker"))
