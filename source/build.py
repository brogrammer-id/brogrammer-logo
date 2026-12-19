#!/usr/bin/env python3
"""Build brogrammer.id logo concepts (round 1). Outputs SVGs into ./out"""
import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

WEIGHT = sys.argv[1] if len(sys.argv) > 1 else "SemiBold"
FONT = TTFont(f"/usr/share/fonts/opentype/inter/InterDisplay-{WEIGHT}.otf")
GS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()
UPM = FONT["head"].unitsPerEm
HMTX = FONT["hmtx"]

INK = "#111111"
SOFT = "#6B6B6B"


def n(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s if s != "-0" else "0"


def glyph_bounds(name):
    bp = BoundsPen(GS)
    GS[name].draw(bp)
    return bp.bounds  # xMin,yMin,xMax,yMax in font units


def glyph_path(name, scale, x, baseline):
    pen = SVGPathPen(GS, ntos=n)
    tp = TransformPen(pen, (scale, 0, 0, -scale, x, baseline))
    GS[name].draw(tp)
    return pen.getCommands()


def circle_path(cx, cy, r):
    return (f"M{n(cx - r)} {n(cy)}A{n(r)} {n(r)} 0 1 1 {n(cx + r)} {n(cy)}"
            f"A{n(r)} {n(r)} 0 1 1 {n(cx - r)} {n(cy)}Z")


STEM_U = glyph_bounds("l")[2] - glyph_bounds("l")[0]  # stem width, font units
ASC_U = glyph_bounds("b")[3]  # ascender height of b
XH_U = FONT["OS/2"].sxHeight


def wordmark(text_before, size, x0, baseline, tracking=0.0, dot_scale=1.3):
    """Return (paths_main, paths_id, advance_end_x). Text: 'rogrammer' etc, then .id with round dots."""
    s = size / UPM
    x = x0
    main, idp = [], []
    D = STEM_U * s * dot_scale
    r = D / 2
    for ch in text_before:
        g = CMAP[ord(ch)]
        main.append(glyph_path(g, s, x, baseline))
        x += HMTX[g][0] * s + tracking * size
    # round period
    adv = HMTX["period"][0] * s
    idp.append(circle_path(x + adv / 2, baseline - r + 0.012 * size, r))
    x += adv + tracking * size
    # dotless i + round dot
    gi = CMAP[0x131]
    idp.append(glyph_path(gi, s, x, baseline))
    bi = glyph_bounds(gi)
    cx = x + (bi[0] + bi[2]) / 2 * s
    top_i = glyph_bounds("i")[3] * s
    idp.append(circle_path(cx, baseline - top_i + r, r))
    x += HMTX[gi][0] * s + tracking * size
    gd = CMAP[ord("d")]
    idp.append(glyph_path(gd, s, x, baseline))
    x += HMTX[gd][0] * s
    return main, idp, x


def svg(w, h, body, title):
    w = math.ceil(w)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" width="{n(w)}" height="{n(h)}" '
            f'role="img" aria-labelledby="t"><title id="t">{title}</title>{body}</svg>\n')


def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)


# ---------------------------------------------------------------- symbols (viewBox 256)
STEM = 32

# A — "b" with the .id dot inside the counter.  stem 60..92, ring centre (128,148) R68 r36, dot r16
def sym_a_path(dx=0.0, dy=0.0, k=1.0, w=30):
    def P(x, y):
        return f"{n(x * k + dx)} {n(y * k + dy)}"
    R, cx, cy = 68, 128, 148
    r_in = R - w
    xs = cx - r_in                          # stem right edge == counter left edge
    off = math.sqrt(R * R - r_in * r_in)
    yi, yj = cy - off, cy + off             # outer circle meets stem's right edge
    d = (f"M{P(60, 40)}H{n(xs * k + dx)}V{n(yi * k + dy)}"
         f"A{n(R * k)} {n(R * k)} 0 1 1 {P(xs, yj)}V{n(216 * k + dy)}H{n(60 * k + dx)}Z")
    d += circle_path(cx * k + dx, cy * k + dy, r_in * k)  # counter (evenodd)
    d += circle_path(cx * k + dx, cy * k + dy, 14 * k)
    return d


# B — "Forward b": squared bowl, 45-degree ascender cut, round period outside
def sym_b_body(dx=0.0, fill=INK):
    # bounds x 36..232 -> centre 134; shift so centre = 128
    X = lambda v: n(v + dx)
    outer = (f"M{X(36)} 40H{X(68)}V80H{X(124)}A48 48 0 0 1 {X(172)} 128V168A48 48 0 0 1 {X(124)} 216H{X(36)}Z")
    counter = (f"M{X(84)} 112H{X(124)}A16 16 0 0 1 {X(140)} 128V168A16 16 0 0 1 {X(124)} 184H{X(84)}"
               f"A16 16 0 0 1 {X(68)} 168V128A16 16 0 0 1 {X(84)} 112Z")
    dot = circle_path(216 + dx, 200, 16)
    return f'<path fill="{fill}" fill-rule="evenodd" d="{outer}{counter}{dot}"/>'


def sym_b():
    return svg(256, 256, sym_b_body(dx=-6), "brogrammer.id mark B")


# C — doorway arch + dot
def sym_c_path():
    d = ("M56 216V112A72 72 0 0 1 200 112V216H168V112A40 40 0 0 0 88 112V216Z")
    d += circle_path(128, 174, 18)
    return d


def sym_a():
    return svg(256, 256, f'<path fill="{INK}" fill-rule="evenodd" d="{sym_a_path()}"/>', "brogrammer.id mark A")


def sym_c():
    return svg(256, 256, f'<path fill="{INK}" fill-rule="evenodd" d="{sym_c_path()}"/>', "brogrammer.id mark C")


# ---------------------------------------------------------------- lockups (height 256)
def lockup_symbol_plus_word(sym_body, sym_w=256, size=120, gap=48, baseline_mode="center"):
    s = size / UPM
    xh = XH_U * s
    baseline = 128 + xh / 2 + 4
    pad_r = 40
    main, idp, xend = wordmark("brogrammer", size, sym_w + gap, baseline)
    w = xend + pad_r
    body = (f'<g id="symbol">{sym_body}</g><g id="wordmark">'
            f'<path fill="{INK}" d="{"".join(main)}"/>'
            f'<path fill="{SOFT}" d="{"".join(idp)}"/></g>')
    return w, body


def lockup_a():
    # custom b (symbol A) is the first letter of the wordmark. scale so b ascender == Inter b ascender.
    # choose font size so ascender height = 176 (symbol content 40..216)
    size = 176 / (ASC_U / UPM)
    s = size / UPM
    # scale of custom b: its height 176 already matches; stems should match Inter stem -> report
    stem_inter = STEM_U * s
    print(f"[A] Inter stem at ascender=176: {stem_inter:.1f} (custom stem 32)")
    baseline = 192
    # custom b occupies x 60..196 in symbol space; place with left edge at x=pad
    pad = 40
    b_left = 60
    dx = pad - b_left
    b_path = sym_a_path(dx=dx, dy=-24)
    # advance after b: Inter 'b' advance minus our b extent -> use ring right edge + gap equal to Inter rsb of b
    b_right = 196 + dx
    adv_b = HMTX[CMAP[ord("b")]][0] * s
    rsb = adv_b - glyph_bounds("b")[2] * s
    x_rest = b_right + rsb
    main, idp, xend = wordmark("rogrammer", size, x_rest, baseline)
    w = xend + pad
    body = (f'<g id="wordmark"><path fill="{INK}" fill-rule="evenodd" d="{b_path}"/>'
            f'<path fill="{INK}" d="{"".join(main)}"/>'
            f'<path fill="{SOFT}" d="{"".join(idp)}"/></g>')
    return svg(w, 256, body, "brogrammer.id logo A")


def lockup_b():
    w, body = lockup_symbol_plus_word(sym_b_body(dx=-6), sym_w=256)
    return svg(w, 256, body, "brogrammer.id logo B")


def lockup_c():
    sb = f'<path fill="{INK}" fill-rule="evenodd" d="{sym_c_path()}"/>'
    w, body = lockup_symbol_plus_word(sb, sym_w=256)
    return svg(w, 256, body, "brogrammer.id logo C")


if __name__ == "__main__":
    write("a-symbol.svg", sym_a())
    write("b-symbol.svg", sym_b())
    write("c-symbol.svg", sym_c())
    write("a-lockup.svg", lockup_a())
    write("b-lockup.svg", lockup_b())
    write("c-lockup.svg", lockup_c())
    print("ok", WEIGHT, "stem units", STEM_U, "asc", ASC_U)
