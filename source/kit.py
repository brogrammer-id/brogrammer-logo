#!/usr/bin/env python3
"""brogrammer.id logo kit master files (Block b).
usage: kit.py <InterWeight> <color|reversed>
"""
import math, os, sys

WEIGHT, MODE = sys.argv[1], sys.argv[2]
sys.argv = ["build.py", WEIGHT]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B  # noqa: E402

n = B.n
KIT = os.path.join(B.HERE, "kit", "svg")
os.makedirs(KIT, exist_ok=True)

INK, SIGNAL, SLATE, PAPER = "#0B1F33", "#F26A1B", "#5B6B7B", "#F7F5F0"
if MODE == "color":
    C = dict(b=INK, dot=SIGNAL, word=INK, idl=SLATE, idot=SLATE, pdot=SIGNAL)
    W_STEM = 32
else:  # reversed: thinner geometry against irradiation, lighter id letters
    C = dict(b="#FFFFFF", dot=SIGNAL, word="#FFFFFF", idl="#9DB0C2", idot="#9DB0C2", pdot=SIGNAL)
    W_STEM = 29


# ------------------------------------------------------------ symbol
def sym_parts(w, k=1.0, tx=0.0, ty=0.0):
    gap = 28 if w < 33 else 24
    dot_r = w / 2
    xr = 172
    cxd = xr + gap + dot_r
    cyd = 216 - dot_r + 2  # 2-unit overshoot on the round dot
    dx0 = 128 - (36 + cxd + dot_r) / 2

    def X(x): return k * (x + dx0) + tx
    def Y(y): return k * y + ty
    def pt(x, y): return f"{n(X(x))} {n(Y(y))}"

    R = 48
    outer = (f"M{pt(36, 40)}H{n(X(36 + w))}V{n(Y(80))}H{n(X(124))}A{n(R * k)} {n(R * k)} 0 0 1 {pt(172, 128)}"
             f"V{n(Y(168))}A{n(R * k)} {n(R * k)} 0 0 1 {pt(124, 216)}H{n(X(36))}Z")
    x1, x2, y1, y2, cr = 36 + w, xr - w, 80 + w, 216 - w, w / 2
    a = f"A{n(cr * k)} {n(cr * k)} 0 0 1 "
    counter = (f"M{pt(x1 + cr, y1)}H{n(X(x2 - cr))}{a}{pt(x2, y1 + cr)}V{n(Y(y2 - cr))}{a}{pt(x2 - cr, y2)}"
               f"H{n(X(x1 + cr))}{a}{pt(x1, y2 - cr)}V{n(Y(y1 + cr))}{a}{pt(x1 + cr, y1)}Z")
    bowl = outer + counter
    dot = B.circle_path(X(cxd), Y(cyd), dot_r * k)
    return bowl, dot


def sym_group(w, k=1.0, tx=0.0, ty=0.0, c=None):
    c = c or C
    bowl, dot = sym_parts(w, k, tx, ty)
    return (f'<path fill="{c["b"]}" fill-rule="evenodd" d="{bowl}"/><path fill="{c["dot"]}" d="{dot}"/>')


# ------------------------------------------------------------ wordmark
def word_parts(size, x0, baseline, dot_scale=1.3):
    s = size / B.UPM
    x = x0
    D = B.STEM_U * s * dot_scale
    r = D / 2
    main = []
    for ch in "brogrammer":
        g = B.CMAP[ord(ch)]
        main.append(B.glyph_path(g, s, x, baseline))
        x += B.HMTX[g][0] * s
    adv = B.HMTX["period"][0] * s
    pdot = B.circle_path(x + adv / 2, baseline - r + 0.012 * size, r)
    x += adv
    gi = B.CMAP[0x131]
    idl = [B.glyph_path(gi, s, x, baseline)]
    bi = B.glyph_bounds(gi)
    cx = x + (bi[0] + bi[2]) / 2 * s
    top_i = B.glyph_bounds("i")[3] * s
    idot = B.circle_path(cx, baseline - top_i + r, r)
    x += B.HMTX[gi][0] * s
    gd = B.CMAP[ord("d")]
    idl.append(B.glyph_path(gd, s, x, baseline))
    x += B.HMTX[gd][0] * s
    return dict(main="".join(main), pdot=pdot, idl="".join(idl), idot=idot, xend=x)


def word_group(p, c=None):
    c = c or C
    return (f'<path fill="{c["word"]}" d="{p["main"]}"/><path fill="{c["pdot"]}" d="{p["pdot"]}"/>'
            f'<path fill="{c["idl"]}" d="{p["idl"]}"/><path fill="{c["idot"]}" d="{p["idot"]}"/>')


def svg(w, h, body, title):
    return B.svg(w, math.ceil(h), body, title)


def write(name, content):
    with open(os.path.join(KIT, name), "w") as f:
        f.write(content)


SUF = "color" if MODE == "color" else "reversed"
TITLE = "brogrammer.id"

# ---- symbol (standard + small cut)
write(f"brogrammer-symbol-{SUF}.svg", svg(256, 256, sym_group(W_STEM), f"{TITLE} symbol"))
small_w = 36 if MODE == "color" else 34
write(f"brogrammer-symbol-small-{SUF}.svg", svg(256, 256, sym_group(small_w), f"{TITLE} symbol small"))

# ---- wordmark only
SIZE = 128
s = SIZE / B.UPM
asc, desc, xh = B.ASC_U * s, -B.glyph_bounds("g")[1] * s, B.XH_U * s
PAD = 40
base = PAD + asc
p = word_parts(SIZE, PAD, base)
write(f"brogrammer-wordmark-{SUF}.svg",
      svg(p["xend"] + PAD, base + desc + PAD, f'<g id="wordmark">{word_group(p)}</g>', f"{TITLE} wordmark"))

# ---- horizontal lockup
GAP = 48
baseline = 128 + xh / 2 + 4
p = word_parts(SIZE, 256 + GAP, baseline)
body = f'<g id="symbol">{sym_group(W_STEM)}</g><g id="wordmark">{word_group(p)}</g>'
write(f"brogrammer-horizontal-{SUF}.svg", svg(p["xend"] + PAD, 256, body, f"{TITLE} logo"))

# ---- stacked lockup
pw = word_parts(SIZE, 0, 0)
W = pw["xend"] + 2 * PAD
K = 1.5
tx, ty = W / 2 - 128 * K, 40 - 40 * K
sym_bottom = K * 218 + ty
top_word = sym_bottom + 64
baseline_s = top_word + asc
p = word_parts(SIZE, PAD, baseline_s)
body = f'<g id="symbol">{sym_group(W_STEM, K, tx, ty)}</g><g id="wordmark">{word_group(p)}</g>'
write(f"brogrammer-stacked-{SUF}.svg", svg(W, baseline_s + desc + PAD, body, f"{TITLE} logo stacked"))

# ---- tiles (only once, from reversed pass)
if MODE == "reversed":
    tile = lambda rx: f'<rect width="256" height="256" rx="{rx}" fill="{INK}"/>'
    write("brogrammer-app-icon.svg",
          svg(256, 256, tile(56) + sym_group(W_STEM, 0.78, 128 - 128 * 0.78, 129 - 129 * 0.78), f"{TITLE} app icon"))
    write("brogrammer-favicon.svg",
          svg(256, 256, tile(56) + sym_group(small_w, 0.92, 128 - 128 * 0.92, 129 - 129 * 0.92), f"{TITLE} favicon"))
    write("brogrammer-avatar.svg",
          svg(256, 256, f'<rect width="256" height="256" fill="{INK}"/>' + sym_group(W_STEM, 0.72, 128 - 128 * 0.72, 129 - 129 * 0.72),
              f"{TITLE} avatar"))
print("done", WEIGHT, MODE)
