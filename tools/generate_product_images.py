"""Generates the Diva Essence product / hero / category artwork as SVG files.

Run from the project root:
    python tools/generate_product_images.py

Output goes to assets/products/ (one SVG per product) and assets/scenes/
(hero + category compositions). Everything shares one lighting style, one
backdrop language and one brand mark so the catalogue reads as a single set.
"""
from xml.sax.saxutils import escape
import itertools
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PRODUCTS = os.path.join(ROOT, "assets", "products")
OUT_SCENES = os.path.join(ROOT, "assets", "scenes")

# ---------------------------------------------------------------- colour utils
def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    ra, rb = _rgb(a), _rgb(b)
    return "#%02x%02x%02x" % tuple(round(ra[i] + (rb[i] - ra[i]) * t) for i in range(3))


def light(c, t):
    return mix(c, "#ffffff", t)


def dark(c, t):
    return mix(c, "#000000", t)


# ------------------------------------------------------------- svg primitives
DEFS = []
_ids = itertools.count(1)


def _gid():
    return "g%d" % next(_ids)


def cyl(color):
    """Horizontal gradient that makes a flat shape read as a glossy cylinder."""
    i = _gid()
    DEFS.append(
        f'<linearGradient id="{i}" x1="0" x2="1" y1="0" y2="0">'
        f'<stop offset="0" stop-color="{dark(color, .42)}"/>'
        f'<stop offset=".08" stop-color="{dark(color, .12)}"/>'
        f'<stop offset=".24" stop-color="{light(color, .55)}"/>'
        f'<stop offset=".42" stop-color="{light(color, .08)}"/>'
        f'<stop offset=".72" stop-color="{dark(color, .22)}"/>'
        f'<stop offset=".9" stop-color="{dark(color, .45)}"/>'
        f'<stop offset=".96" stop-color="{light(color, .22)}"/>'
        f'<stop offset="1" stop-color="{dark(color, .4)}"/></linearGradient>'
    )
    return f"url(#{i})"


def vert(c1, c2):
    i = _gid()
    DEFS.append(
        f'<linearGradient id="{i}" x1="0" x2="0" y1="0" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )
    return f"url(#{i})"


def metal(color="#d9b26a"):
    i = _gid()
    DEFS.append(
        f'<linearGradient id="{i}" x1="0" x2="1" y1="0" y2="0">'
        f'<stop offset="0" stop-color="{dark(color, .35)}"/>'
        f'<stop offset=".2" stop-color="{light(color, .65)}"/>'
        f'<stop offset=".45" stop-color="{color}"/>'
        f'<stop offset=".75" stop-color="{light(color, .35)}"/>'
        f'<stop offset="1" stop-color="{dark(color, .4)}"/></linearGradient>'
    )
    return f"url(#{i})"


def rect(x, y, w, h, r, fill, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" {extra}/>'


def shine(x, y, w, h, op=0.45):
    i = _gid()
    DEFS.append(
        f'<linearGradient id="{i}" x1="0" x2="0" y1="0" y2="1">'
        f'<stop offset="0" stop-color="#fff" stop-opacity="{min(1, op * 1.9):.2f}"/>'
        f'<stop offset=".55" stop-color="#fff" stop-opacity="{op * .55:.2f}"/>'
        f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
    )
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w / 2}" fill="url(#{i})"/>'


def shadow(w):
    return (
        f'<ellipse cx="0" cy="6" rx="{w * .72:.1f}" ry="20" fill="#2a1840" opacity=".16" filter="url(#soft)"/>'
        f'<ellipse cx="0" cy="3" rx="{w * .5:.1f}" ry="7" fill="#1a0d2e" opacity=".42" filter="url(#tight)"/>'
    )


def label(cx, cy, w, h, title, sub="", ink="#3a2a5c", bg="#fffaf5", gold="#b8924a"):
    title, sub = escape(title), escape(sub)
    lid = _gid()
    DEFS.append(
        f'<linearGradient id="{lid}" x1="0" x2="1" y1="0" y2="0">'
        f'<stop offset="0" stop-color="{dark(bg, .16)}"/><stop offset=".22" stop-color="{bg}"/>'
        f'<stop offset=".62" stop-color="{light(bg, .3)}"/><stop offset="1" stop-color="{dark(bg, .2)}"/></linearGradient>'
    )
    out = rect(cx - w / 2, cy - h / 2, w, h, 6, f"url(#{lid})", 'opacity=".97"')
    out += rect(cx - w / 2, cy - h / 2, w, 1.4, 0, "#fff", 'opacity=".7"')
    out += (
        f'<text x="{cx}" y="{cy - h * .12:.1f}" text-anchor="middle" font-family="Georgia,serif" '
        f'font-size="{max(7.5, min(17, ((w - 16) / max(len(title), 1) - 1.4) / 0.66)):.1f}" letter-spacing="1.4" font-weight="700" fill="{ink}">{title}</text>'
    )
    if sub:
        out += (
            f'<text x="{cx}" y="{cy + h * .2:.1f}" text-anchor="middle" font-family="Georgia,serif" '
            f'font-size="10.5" font-style="italic" fill="{gold}">{sub}</text>'
        )
    out += f'<rect x="{cx - w / 2 + 10}" y="{cy + h / 2 - 12}" width="{w - 20}" height="1.6" fill="{gold}" opacity=".7"/>'
    return out


# ------------------------------------------------------------------ products
# Every function draws centred on x=0 with the base sitting on y=0.
def shampoo(p):
    c = p["color"]
    cap = p.get("cap", "#fbf6fc")
    W, H = 176, 290
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 40, cyl(c))
    b += rect(-48, -H - 26, 96, 36, 10, cyl(cap))
    b += rect(-58, -H - 92, 116, 70, 18, cyl(cap))
    b += rect(-14, -H - 104, 28, 16, 6, cyl(dark(cap, .12)))
    b += shine(-W / 2 + 14, -H + 36, 15, H - 90)
    b += label(0, -150, 124, 124, p["title"], p.get("sub", ""))
    return b


def oilbottle(p):
    c = p["color"]
    W, H = 138, 270
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 36, cyl(c), 'opacity=".95"')
    b += rect(-34, -H - 54, 68, 70, 12, cyl(light(c, .25)))
    b += rect(-42, -H - 86, 84, 40, 10, metal("#d9b26a"))
    b += shine(-W / 2 + 12, -H + 50, 13, H - 110, .5)
    b += label(0, -128, 108, 112, p["title"], p.get("sub", ""))
    return b


def tube(p):
    """Tube standing on its cap."""
    c = p["color"]
    cap = p.get("cap", "#fffaf5")
    W, H = 150, 330
    b = shadow(W)
    b += rect(-48, -64, 96, 64, 14, cyl(cap))
    body = f'M{-W / 2},-64 L{-W / 2 + 6},{-H} L{W / 2 - 6},{-H} L{W / 2},-64 Z'
    b += f'<path d="{body}" fill="{cyl(c)}"/>'
    b += rect(-W / 2 + 6, -H - 14, W - 12, 18, 3, cyl(dark(c, .12)))
    for i in range(7):
        b += f'<rect x="{-W / 2 + 12 + i * 20}" y="{-H - 12}" width="2" height="14" fill="#000" opacity=".12"/>'
    b += shine(-W / 2 + 18, -H + 30, 12, H - 120)
    b += label(0, -190, 106, 118, p["title"], p.get("sub", ""))
    return b


def jar(p):
    c = p["color"]
    lid = p.get("cap", "#f7f1fa")
    W, H = p.get("w", 230), p.get("h", 150)
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 26, cyl(c))
    b += rect(-W / 2 - 6, -H - 56, W + 12, 64, 20, cyl(lid))
    b += rect(-W / 2 + 12, -H - 46, W - 24, 6, 3, "#fff", 'opacity=".25"')
    b += shine(-W / 2 + 18, -H + 22, 13, H - 50)
    b += label(0, -H / 2 - 4, W * .56, H * .62, p["title"], p.get("sub", ""))
    return b


def tin(p):
    c = p["color"]
    W, H = 200, 74
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 24, cyl(c))
    b += rect(-W / 2 - 4, -H - 22, W + 8, 34, 16, cyl(light(c, .3)))
    b += f'<text x="0" y="{-H - 1}" text-anchor="middle" font-family="Georgia,serif" font-size="17" letter-spacing="3" font-weight="700" fill="{dark(c, .55)}">{p["title"]}</text>'
    b += shine(-W / 2 + 16, -H - 14, 90, 7, .4)
    return b


def dropper(p, ox=0, scale=1.0):
    c = p["color"]
    W, H = 118, 220
    b = f'<g transform="translate({ox},0) scale({scale})">'
    b += shadow(W)
    b += rect(-W / 2, -H, W, H, 26, cyl(c), 'opacity=".96"')
    b += rect(-W / 2 + 10, -H * .62, W - 20, H * .55, 14, cyl(light(c, .5)), 'opacity=".55"')
    b += rect(-34, -H - 30, 68, 40, 8, metal("#d9b26a"))
    b += f'<path d="M-24,{-H - 30} C-24,{-H - 108} 24,{-H - 108} 24,{-H - 30} Z" fill="{cyl("#2a1d44")}"/>'
    b += shine(-W / 2 + 12, -H + 30, 11, H - 90, .5)
    b += label(0, -92, 88, 78, p["title"], "", gold=p.get("gold", "#b8924a"))
    return b + "</g>"


def serum(p):
    return dropper(p)


def serum_set(p):
    a = dict(p)
    b2 = dict(p, color=light(p["color"], .2), title=p.get("title2", "SERUM"))
    return dropper(a, -78, .95) + dropper(b2, 78, .95)


def pump(p):
    c = p["color"]
    W, H = p.get("w", 116), p.get("h", 230)
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 20, cyl(c), 'opacity=".95"')
    b += rect(-W / 2 + 8, -H * .55, W - 16, H * .5, 12, cyl(light(c, .3)), 'opacity=".45"')
    b += rect(-14, -H - 36, 28, 40, 6, cyl(p.get("cap", "#d9b26a")))
    b += rect(-30, -H - 62, 70, 26, 10, cyl(p.get("cap", "#d9b26a")))
    b += shine(-W / 2 + 10, -H + 26, 11, H - 70, .5)
    b += label(0, -92, W * .78, 84, p["title"], p.get("sub", ""))
    return b


def sprayer(p):
    c = p["color"]
    W, H = 122, 250
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 24, cyl(c), 'opacity=".93"')
    b += rect(-36, -H - 46, 72, 56, 12, cyl("#fffaf5"))
    b += rect(-16, -H - 76, 54, 32, 10, cyl("#fffaf5"))
    b += rect(30, -H - 70, 16, 10, 4, cyl("#e4d3ee"))
    b += shine(-W / 2 + 11, -H + 30, 11, H - 80, .5)
    b += label(0, -112, 92, 96, p["title"], p.get("sub", ""))
    return b


def foundation(p):
    c = p["color"]
    cap = p.get("cap", "#1f1730")
    W, H = 128, 210
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 22, cyl("#f6f0f5"), 'opacity=".96"')
    b += rect(-W / 2 + 9, -H + 56, W - 18, H - 66, 14, cyl(c))
    b += shine(-W / 2 + 14, -H + 20, 11, H - 52, .55)
    b += rect(-14, -H - 34, 28, 38, 6, cyl(cap))
    b += rect(-34, -H - 58, 70, 28, 10, cyl(cap))
    b += f'<text x="0" y="{-H + 36}" text-anchor="middle" font-family="Georgia,serif" font-size="12" letter-spacing="2.2" font-weight="700" fill="{dark(c, .5)}">{p["title"]}</text>'
    b += f'<text x="0" y="{-H + 49}" text-anchor="middle" font-family="Georgia,serif" font-size="9.5" font-style="italic" fill="#b8924a">{p.get("sub", "")}</text>'
    return b


def bbtube(p):
    c = p["color"]
    cap = p.get("cap", "#fffaf5")
    W, H = 118, 300
    b = shadow(W)
    b += rect(-36, -56, 72, 56, 12, cyl(cap))
    b += f'<path d="M{-W / 2},-56 L{-W / 2 + 5},{-H} L{W / 2 - 5},{-H} L{W / 2},-56 Z" fill="{cyl("#fbf2ec")}"/>'
    b += f'<path d="M{-W / 2 + 4},-170 L{-W / 2 + 6},{-H + 52} L{W / 2 - 6},{-H + 52} L{W / 2 - 4},-170 Z" fill="{cyl(c)}" opacity=".9"/>'
    b += rect(-W / 2 + 5, -H - 12, W - 10, 16, 3, cyl(dark("#fbf2ec", .1)))
    b += shine(-W / 2 + 14, -H + 24, 10, H - 100)
    b += label(0, -208, 84, 84, p["title"], p.get("sub", ""))
    return b


def concealer(p):
    c = p["color"]
    W, H = 70, 280
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 18, cyl(c))
    b += rect(-W / 2 - 3, -H - 70, W + 6, 76, 14, cyl(p.get("cap", "#1f1730")))
    b += rect(-W / 2 + 6, -H + 30, W - 12, 8, 3, metal("#d9b26a"))
    b += shine(-W / 2 + 9, -H + 56, 9, H - 120)
    b += f'<text transform="translate(5,-110) rotate(-90)" text-anchor="middle" font-family="Georgia,serif" font-size="14" letter-spacing="3" font-weight="700" fill="{dark(c, .55)}">{p["title"]}</text>'
    return b


def lipstick(p):
    c = p["color"]
    case = p.get("case", "#d9b26a")
    W = 84
    b = shadow(W + 40)
    b += rect(-W / 2, -150, W, 150, 8, metal(case) if case.startswith("#d") or case.startswith("#e") else cyl(case))
    b += rect(-W / 2 - 3, -184, W + 6, 40, 6, cyl(dark(case, .2)))
    b += f'<path d="M{-W / 2 + 10},-184 L{-W / 2 + 10},-262 Q{-W / 2 + 10},-290 {-W / 2 + 28},-298 L{W / 2 - 10},-250 L{W / 2 - 10},-184 Z" fill="{cyl(c)}"/>'
    b += f'<path d="M{-W / 2 + 12},-258 L{W / 2 - 12},-244" stroke="#fff" stroke-width="3" opacity=".25"/>'
    b += shine(-W / 2 + 8, -140, 9, 110, .5)
    b += rect(-W / 2 + 14, -96, W - 28, 1.8, 1, "#fff", 'opacity=".5"')
    b += f'<text x="0" y="-62" text-anchor="middle" font-family="Georgia,serif" font-size="9.5" letter-spacing="1.8" font-weight="700" fill="#fff" opacity=".9">{p["title"]}</text>'
    return b


def gloss(p):
    c = p["color"]
    W, H = 74, 230
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 24, cyl(c), 'opacity=".9"')
    b += rect(-W / 2 + 8, -H + 70, W - 16, H - 90, 16, cyl(light(c, .35)), 'opacity=".55"')
    b += rect(-W / 2 - 2, -H - 66, W + 4, 70, 14, metal(p.get("cap", "#d9b26a")))
    b += shine(-W / 2 + 9, -H + 24, 9, H - 70, .6)
    b += f'<text transform="translate(4,-92) rotate(-90)" text-anchor="middle" font-family="Georgia,serif" font-size="12.5" letter-spacing="3" font-weight="700" fill="#fff" opacity=".9">{p["title"]}</text>'
    return b


def pen(p):
    c = p["color"]
    b = '<g transform="rotate(-18)">'
    b += shadow(80).replace('cy="4"', 'cy="30"')
    b += rect(-22, -330, 44, 330, 14, cyl(c))
    b += rect(-25, -392, 50, 74, 10, cyl(p.get("cap", "#1f1730")))
    b += rect(-25, -318, 50, 10, 3, metal("#d9b26a"))
    b += f'<path d="M-12,0 L12,0 L3,40 L-3,40 Z" fill="{dark(c, .45)}"/>'
    b += shine(-17, -300, 8, 260, .45)
    b += f'<text transform="translate(5,-150) rotate(-90)" text-anchor="middle" font-family="Georgia,serif" font-size="13" letter-spacing="3" font-weight="700" fill="#fff" opacity=".92">{p["title"]}</text>'
    return b + "</g>"


def mascara(p):
    c = p["color"]
    W, H = 92, 250
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 18, cyl(c))
    b += rect(-W / 2 - 3, -H - 82, W + 6, 88, 14, cyl(p.get("cap", "#1f1730")))
    b += rect(-W / 2 + 4, -H + 4, W - 8, 8, 3, metal("#d9b26a"))
    b += shine(-W / 2 + 11, -H + 34, 10, H - 80)
    b += f'<text transform="translate(5,-92) rotate(-90)" text-anchor="middle" font-family="Georgia,serif" font-size="14" letter-spacing="3.4" font-weight="700" fill="#fff" opacity=".92">{p["title"]}</text>'
    return b


def perfume(p):
    c = p["color"]
    shape = p.get("shape", "rect")
    glass = "#f4eef8"
    b = ""
    if shape == "round":
        R = 100
        b += shadow(R * 2)
        b += f'<circle cx="0" cy="{-R}" r="{R}" fill="{cyl(glass)}" opacity=".96"/>'
        b += f'<path d="M{-R + 12},{-R} A{R - 12},{R - 12} 0 0 0 {R - 12},{-R} Z" fill="{cyl(c)}"/>'
        b += rect(-30, -2 * R - 36, 60, 44, 8, metal("#d9b26a"))
        b += rect(-38, -2 * R - 108, 76, 74, 16, cyl(p.get("cap", "#2a1d44")))
        b += shine(-R + 20, -R - 64, 14, 80, .55)
        cy = -R + 24
    elif shape == "tall":
        W, H = 116, 270
        b += shadow(W)
        b += rect(-W / 2, -H, W, H, 14, cyl(glass), 'opacity=".96"')
        b += rect(-W / 2 + 9, -H + 52, W - 18, H - 62, 8, cyl(c))
        b += rect(-24, -H - 30, 48, 34, 6, metal("#d9b26a"))
        b += rect(-34, -H - 118, 68, 92, 12, cyl(p.get("cap", "#2a1d44")))
        b += shine(-W / 2 + 14, -H + 60, 12, H - 90, .55)
        cy = -H / 2 + 40
    elif shape == "cube":
        W, H = 190, 190
        b += shadow(W)
        b += rect(-W / 2, -H, W, H, 12, cyl(glass), 'opacity=".96"')
        b += rect(-W / 2 + 10, -H + 56, W - 20, H - 66, 6, cyl(c))
        b += rect(-30, -H - 24, 60, 30, 6, metal("#d9b26a"))
        b += rect(-52, -H - 96, 104, 76, 14, cyl(p.get("cap", "#2a1d44")))
        b += shine(-W / 2 + 16, -H + 62, 14, H - 90, .55)
        cy = -H / 2 + 26
    else:
        W, H = 164, 220
        b += shadow(W)
        b += rect(-W / 2, -H, W, H, 18, cyl(glass), 'opacity=".96"')
        b += rect(-W / 2 + 10, -H + 52, W - 20, H - 62, 10, cyl(c))
        b += rect(-24, -H - 26, 48, 30, 6, metal("#d9b26a"))
        b += rect(-44, -H - 92, 88, 70, 14, cyl(p.get("cap", "#2a1d44")))
        b += shine(-W / 2 + 16, -H + 60, 13, H - 86, .55)
        cy = -H / 2 + 30
    width = {"round": 150, "tall": 92, "cube": 150, "rect": 130}[shape]
    fs = min(14, width / (len(p["title"]) * 0.95))
    b += f'<text x="0" y="{cy:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="{fs:.1f}" letter-spacing="1.6" font-weight="700" fill="{dark(c, .55)}">{escape(p["title"])}</text>'
    b += f'<text x="0" y="{cy + 15:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="{min(9.5, fs * .7):.1f}" font-style="italic" fill="#b8924a">{p.get("sub", "Eau de Parfum")}</text>'
    return b



def compact(p):
    c = p["color"]
    R = 104
    b = shadow(R * 2)
    b += f'<circle cx="0" cy="{-R}" r="{R}" fill="{metal("#d9b26a")}"/>'
    b += f'<circle cx="0" cy="{-R}" r="{R - 14}" fill="{cyl(c)}"/>'
    b += f'<circle cx="0" cy="{-R}" r="{R - 30}" fill="#fff" opacity=".12"/>'
    b += shine(-R + 28, -R - 56, 14, 70, .5)
    b += f'<text x="0" y="{-R + 6}" text-anchor="middle" font-family="Georgia,serif" font-size="16" letter-spacing="3" font-weight="700" fill="{dark(c, .55)}">{escape(p["title"])}</text>'
    b += f'<text x="0" y="{-R + 24}" text-anchor="middle" font-family="Georgia,serif" font-size="10.5" font-style="italic" fill="{dark(c, .45)}">{escape(p.get("sub", ""))}</text>'
    return b


def palette(p):
    W, H = 250, 175
    b = shadow(W)
    b += rect(-W / 2, -H, W, H, 18, cyl(p["color"]))
    b += rect(-W / 2 + 8, -H + 8, W - 16, H - 16, 12, "#000", 'opacity=".18"')
    pans = p.get("pans", ["#d9a08e"] * 6)
    for i, col in enumerate(pans):
        cx = -78 + (i % 3) * 78
        cy = -H + 52 + (i // 3) * 78
        b += f'<circle cx="{cx}" cy="{cy}" r="31" fill="{col}"/>'
        b += f'<circle cx="{cx}" cy="{cy}" r="31" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>'
        b += f'<ellipse cx="{cx - 9}" cy="{cy - 11}" rx="11" ry="6" fill="#fff" opacity=".35"/>'
    b += shine(-W / 2 + 10, -H + 10, 10, H - 20, .25)
    return b


def skincare_set(p):
    c = p["color"]
    out = jar(dict(p, title="CREAM", sub="", w=170, h=110, cap=light(c, .5)))
    out = f'<g transform="translate(-82,0) scale(.86)">{out}</g>'
    out += f'<g transform="translate(78,0) scale(.82)">{tube(dict(color=light(c, .35), title="GEL", sub=""))}</g>'
    out += f'<g transform="translate(2,0) scale(.95)">{dropper(dict(color=dark(c, .05), title="SERUM"), 0, 1)}</g>'
    return out


DRAW = {
    "shampoo": shampoo, "oil": oilbottle, "tube": tube, "jar": jar, "tin": tin,
    "serum": serum, "serumset": serum_set, "pump": pump, "spray": sprayer,
    "foundation": foundation, "bbtube": bbtube, "concealer": concealer,
    "lipstick": lipstick, "gloss": gloss, "pen": pen, "mascara": mascara,
    "perfume": perfume, "skinset": skincare_set, "compact": compact, "palette": palette,
}

# ------------------------------------------------------------------ backdrop
SECTION_BG = {
    "haircare": ("#f3ebfa", "#d9c8ee", "#c8aee3"),
    "skincare": ("#fbeef4", "#efd3e4", "#e3b9d3"),
    "makeup": ("#faeaf0", "#eccfde", "#dcaec6"),
    "perfumes": ("#efe7f8", "#d3c2ea", "#b9a1dc"),
}


def backdrop(section, W=600, H=600):
    a, b, c = SECTION_BG[section]
    DEFS.append(
        f'<radialGradient id="bg" cx=".3" cy=".18" r="1.05"><stop offset="0" stop-color="{a}"/>'
        f'<stop offset=".62" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>'
        '<filter id="soft" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="9"/></filter>'
        '<filter id="blurbig" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="28"/></filter>'
        '<filter id="tight" x="-30%" y="-200%" width="160%" height="500%"><feGaussianBlur stdDeviation="3.5"/></filter>'
        '<filter id="bokeh" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>'
        '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7"/>'
        '<feColorMatrix values="0 0 0 0 .25  0 0 0 0 .18  0 0 0 0 .32  0 0 0 .5 0"/></filter>'
        '<radialGradient id="vig" cx=".5" cy=".45" r=".78"><stop offset=".6" stop-color="#2a1840" stop-opacity="0"/><stop offset="1" stop-color="#2a1840" stop-opacity=".28"/></radialGradient>'
        '<linearGradient id="floor" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".62"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity=".05"/></linearGradient>'
    )
    s = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>'
    s += f'<circle cx="{W * .82}" cy="{H * .16}" r="150" fill="#fff" opacity=".45" filter="url(#blurbig)"/>'
    s += f'<circle cx="{W * .1}" cy="{H * .86}" r="130" fill="{c}" opacity=".5" filter="url(#blurbig)"/>'
    s += f'<path d="M{W * .5 - 188},{H * .86} L{W * .5 - 188},{H * .34} A188,188 0 0 1 {W * .5 + 188},{H * .34} L{W * .5 + 188},{H * .86} Z" fill="#fff" opacity=".22"/>'
    s += f'<path d="M{W * .5 - 188},{H * .86} L{W * .5 - 188},{H * .34} A188,188 0 0 1 {W * .5 + 188},{H * .34} L{W * .5 + 188},{H * .86}" fill="none" stroke="#d9b26a" stroke-width="1.6" opacity=".55"/>'
    s += f'<ellipse cx="{W / 2}" cy="{H * .85}" rx="{W * .46}" ry="42" fill="url(#floor)"/>'
    s += f'<rect x="0" y="{H * .86}" width="{W}" height="{H * .14}" fill="#fff" opacity=".16"/>'
    for bx, by, br, bo in [(.12, .2, 30, .5), (.22, .1, 18, .4), (.86, .3, 38, .45), (.92, .55, 22, .35), (.7, .08, 16, .4), (.05, .6, 24, .3)]:
        s += f'<circle cx="{W * bx:.0f}" cy="{H * by:.0f}" r="{br}" fill="#fff" opacity="{bo}" filter="url(#bokeh)"/>'
    return s


def svg_wrap(inner, W=600, H=600):
    defs = "".join(DEFS)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
        f"<defs>{defs}</defs>{inner}</svg>"
    )


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def slugify(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def render_product(spec):
    DEFS.clear()
    bg = backdrop(spec["section"])
    body = DRAW[spec["kind"]](spec)
    scale = spec.get("scale", 1.2)
    DEFS.append(
        '<linearGradient id="fadeg" gradientUnits="userSpaceOnUse" x1="0" y1="500" x2="0" y2="640">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<mask id="fade" maskUnits="userSpaceOnUse" x="0" y="480" width="600" height="180"><rect x="0" y="480" width="600" height="180" fill="url(#fadeg)"/></mask>'
    )
    prod = f'<g id="prod" transform="translate(300,500) scale({scale})">{body}</g>'
    # soft mirrored reflection on the glossy floor, fading out
    refl = '<use href="#prod" transform="translate(0,1000) scale(1,-1)" mask="url(#fade)" opacity=".5"/>'
    inner = bg + refl + prod
    inner += '<rect width="600" height="600" fill="url(#vig)"/>'
    inner += '<rect width="600" height="600" filter="url(#grain)" opacity=".16"/>'
    inner += '<text x="300" y="574" text-anchor="middle" font-family="Georgia,serif" font-size="12" letter-spacing="6" fill="#8a6fb0" opacity=".7">DIVA ESSENCE</text>'
    return svg_wrap(inner)


# ------------------------------------------------------------------ catalogue
def P(section, name, kind, color, title, sub="", **kw):
    d = dict(section=section, name=name, kind=kind, color=color, title=title, sub=sub)
    d.update(kw)
    return d


CAT = [
    # Haircare
    P("haircare", "Sunsilk Shampoo", "shampoo", "#f2a8c4", "SHAMPOO", "Silk & Shine"),
    P("haircare", "Tresemme Shampoo", "shampoo", "#5b4690", "SHAMPOO", "Salon Gloss", cap="#e9dff5"),
    P("haircare", "Coconut Hair Oil", "oil", "#e8cf96", "COCONUT", "Hair Oil"),
    # Skincare
    P("skincare", "CeraVe Sunblock", "tube", "#a9cdee", "SUNBLOCK", "SPF 50"),
    P("skincare", "Rivaj Sunblock", "tube", "#f5d27c", "SUNBLOCK", "SPF 30"),
    P("skincare", "Beauty of Joseon Skincare", "skinset", "#cfae7c", "RITUAL", ""),
    P("skincare", "Aloe Vera Herbal Gel", "tube", "#a8dbb4", "ALOE VERA", "Soothing Gel"),
    P("skincare", "Face Serum Set", "serumset", "#e0a86a", "SERUM", "", title2="VIT C"),
    P("skincare", "Skincare Essentials Set", "skinset", "#c9a6e3", "RITUAL", ""),
    P("skincare", "Cleansing Face Mask", "jar", "#d6ecd9", "CLEANSE", "Face Mask", cap="#fffaf5"),
    P("skincare", "Mud Face Mask", "jar", "#9c7461", "MUD MASK", "Detox", cap="#3a2a2a"),
    P("skincare", "Peel-Off Face Mask", "tube", "#bfdcf3", "PEEL-OFF", "Face Mask", cap="#f5d0e2"),
    P("skincare", "Lip Sleeping Mask", "jar", "#f4a8c1", "LIP MASK", "Overnight", cap="#fffaf5", w=170, h=120),
    P("skincare", "Vaseline Lip Therapy", "tin", "#f4df97", "LIP THERAPY"),
    # Makeup - foundation
    P("makeup", "Miss Rose Beige 1 Foundation", "foundation", "#e8c3a0", "FOUNDATION", "Beige 1", cap="#c98aa4"),
    P("makeup", "Miss Rose Natural Foundation", "foundation", "#dfb68b", "FOUNDATION", "Natural", cap="#c98aa4"),
    P("makeup", "Natural Foundation", "foundation", "#d9ad82", "FOUNDATION", "Natural", cap="#1f1730"),
    P("makeup", "Beige 1 Foundation", "foundation", "#ecc9a8", "FOUNDATION", "Beige 1", cap="#e6e0ee"),
    P("makeup", "Kashees Foundation", "foundation", "#d3a276", "FOUNDATION", "Luxe Matte", cap="#d9b26a"),
    P("makeup", "Kashees Natural Foundation", "foundation", "#c99a6e", "FOUNDATION", "Natural", cap="#b88f4a"),
    P("makeup", "MARS Foundation", "foundation", "#e3b790", "FOUNDATION", "Soft Matte", cap="#7a4a8c"),
    P("makeup", "Miss Rose Matte Ivory Foundation", "foundation", "#f0d7bd", "FOUNDATION", "Matte Ivory", cap="#c98aa4"),
    # BB cream
    P("makeup", "BB Cream", "bbtube", "#efcfb4", "BB CREAM", "Glow"),
    P("makeup", "Beige 1 BB Cream", "bbtube", "#ecc7a3", "BB CREAM", "Beige 1", cap="#f4d3e1"),
    P("makeup", "Beige 2 BB Cream", "bbtube", "#e1b48a", "BB CREAM", "Beige 2", cap="#e6dcf2"),
    P("makeup", "Natural BB Cream", "bbtube", "#e8c4a5", "BB CREAM", "Natural", cap="#d6ecd9"),
    P("makeup", "Liquid Concealer", "concealer", "#ecc5a2", "CONCEALER"),
    P("makeup", "Cossy Primer", "pump", "#f3d9ea", "PRIMER", "Smooth Base", cap="#d9b26a"),
    P("makeup", "Makeup Fixer", "spray", "#cfe3f5", "FIXER", "Setting Mist"),
    # Lipsticks
    P("makeup", "MAC Red Lipstick", "lipstick", "#c4202f", "RED", case="#1f1730"),
    P("makeup", "MAC Red Matte Lipstick", "lipstick", "#a8141f", "MATTE", case="#2b2140"),
    P("makeup", "MAC Maroon Lipstick", "lipstick", "#6d1230", "MAROON", case="#1f1730"),
    P("makeup", "Rosy Pink Lipstick", "lipstick", "#e66a9a", "ROSY", case="#e8a8c4"),
    P("makeup", "Rosy Red Lipstick", "lipstick", "#d83a52", "ROSY", case="#f0b4c8"),
    P("makeup", "Miss Rose Nude Pink Lipstick", "lipstick", "#d99aa5", "NUDE", case="#c98aa4"),
    P("makeup", "Miss Rose Skin Tone Lipstick", "lipstick", "#c98a78", "SKIN", case="#c98aa4"),
    P("makeup", "Miss Rose Brown Matte Lipstick", "lipstick", "#8a4a3c", "BROWN", case="#c98aa4"),
    P("makeup", "Huda Brown Lipstick", "lipstick", "#7a3f32", "BROWN", case="#d9b26a"),
    P("makeup", "Huda Brown Shade Lipstick", "lipstick", "#9a5a46", "SHADE", case="#d9b26a"),
    P("makeup", "Huda Pink Fly Lipstick", "lipstick", "#ee5f93", "PINK", case="#d9b26a"),
    P("makeup", "Huda Skin Shade Lipstick", "lipstick", "#c78d7b", "NUDE", case="#d9b26a"),
    # Gloss
    P("makeup", "MAC Pink Lip Gloss", "gloss", "#f58ab5", "GLOSS", cap="#1f1730"),
    P("makeup", "MAC Glossy Brown Lip Gloss", "gloss", "#b0705a", "GLOSS", cap="#1f1730"),
    P("makeup", "Huda Red Berry Lip Gloss", "gloss", "#c2304f", "BERRY", cap="#d9b26a"),
    P("makeup", "Huda Velvet Brown Lip Gloss", "gloss", "#8c5240", "VELVET", cap="#d9b26a"),
    # Liner
    P("makeup", "ELF Waterproof Liner", "pen", "#2f2a45", "LINER", cap="#e8a8c4"),
    P("makeup", "NYX Epic Ink Liner", "pen", "#1f1b33", "EPIC INK", cap="#7a4a8c"),
    P("makeup", "L'Oreal Liner", "pen", "#3a3050", "LINER", cap="#d9b26a"),
    P("makeup", "MAC Eyeliner", "pen", "#16122a", "EYELINER", cap="#2b2140"),
    P("makeup", "Matte Eyeliner", "pen", "#5a3b52", "MATTE", cap="#c98aa4"),
    # Mascara
    P("makeup", "High Volume Mascara", "mascara", "#2b2140", "VOLUME", cap="#e8a8c4"),
    P("makeup", "MAC Lash Waterproof Mascara", "mascara", "#1f1730", "LASH", cap="#2b2140"),
    P("makeup", "MARS Mascara", "mascara", "#7a4a8c", "MASCARA", cap="#1f1730"),
    P("makeup", "NARS Mascara", "mascara", "#241a3a", "MASCARA", cap="#d9b26a"),
    # Perfume
    P("perfumes", "Dior Perfume", "perfume", "#f0cf8a", "DIVA NOIR", "Eau de Parfum", shape="rect"),
    P("perfumes", "J. Perfumes", "perfume", "#e9a9c6", "J. ROSE", "Eau de Parfum", shape="round", cap="#d9b26a"),
    P("perfumes", "Janan Intense Perfume", "perfume", "#4c3380", "INTENSE", "Eau de Parfum", shape="tall"),
    P("perfumes", "Janan J. Perfume", "perfume", "#8cc9d3", "AZURE", "Eau de Parfum", shape="cube", cap="#e9dff5"),
    P("perfumes", "Zara Perfume", "perfume", "#f3b68a", "AMBER", "Eau de Parfum", shape="rect", cap="#d9b26a"),
    P("haircare", "Pantene Pro-V Conditioner", "shampoo", "#f2b24f", "CONDITIONER", "Smooth & Strong", cap='#fbf6fc'),
    P("haircare", "Garnier Fructis Shampoo", "shampoo", "#7fc47a", "SHAMPOO", "Fortifying", cap='#fbf6fc'),
    P("haircare", "Dove Intense Repair Hair Mask", "jar", "#e9d3b8", "HAIR MASK", "Intense Repair", cap='#fffaf5',w=220,h=140),
    P("haircare", "Elvive Argan Hair Serum", "serum", "#e3a85b", "HAIR SERUM", ""),
    P("skincare", "Nivea Soft Moisturizing Cream", "jar", "#8fb8e8", "NIVEA SOFT", "Light Cream", cap='#2f5fb0',w=230,h=120),
    P("skincare", "Neutrogena Hydro Boost Moisturizer", "jar", "#8ad3e6", "HYDRO BOOST", "Gel Cream", cap='#e8f7fb',w=210,h=130),
    P("skincare", "Garnier Vitamin C Face Serum", "serum", "#f2a64a", "VITAMIN C", "Brightening", gold='#b8924a'),
    P("skincare", "The Ordinary Niacinamide Serum", "serum", "#f2eee6", "NIACINAMIDE", "10% + Zinc"),
    P("skincare", "Cetaphil Gentle Skin Cleanser", "pump", "#e9f1f8", "CLEANSER", "Gentle Skin", cap='#2f6fb0',h=240,w=120),
    P("skincare", "Simple Soothing Facial Toner", "spray", "#dff1ee", "TONER", "Soothing"),
    P("skincare", "Vitamin E Body Lotion", "pump", "#f7e6c8", "BODY LOTION", "Vitamin E", cap='#d9b26a',h=250,w=130),
    P("makeup", "Maybelline Fit Me Foundation", "foundation", "#e2b38a", "FIT ME", "Matte + Poreless", cap='#1f1730'),
    P("makeup", "L'Oreal Infallible Foundation", "foundation", "#d9a87c", "INFALLIBLE", "24H Fresh Wear", cap='#d9b26a'),
    P("makeup", "Maybelline Compact Powder", "compact", "#ecc9a8", "POWDER", "Matte Finish"),
    P("makeup", "Sugar Pop Blush", "compact", "#f08a9c", "BLUSH", "Rosy Glow"),
    P("makeup", "Nude Rose Eyeshadow Palette", "palette", "#2f2338", "SHADOW", "", pans=['#e8c4b0','#d9a08e','#c07f78','#a05a5a','#6d3a45','#f3dcc9']),
    P("makeup", "Maybelline Lash Sensational Mascara", "mascara", "#241a3a", "LASH", "", cap='#e8a8c4'),
    P("makeup", "Lakme Kohl Kajal", "pen", "#1d1a2e", "KAJAL", "", cap='#d9b26a'),
    P("makeup", "Maybelline Creamy Matte Lipstick", "lipstick", "#b5384a", "MATTE", "", case='#2b2140'),
    P("perfumes", "Amber Oud Perfume", "perfume", "#e0b25c", "AMBER OUD", "Eau de Parfum", shape='tall',cap='#2a1d44'),
    P("perfumes", "Rose Musk Perfume", "perfume", "#eaa0bd", "ROSE MUSK", "Eau de Parfum", shape='round',cap='#d9b26a'),
    P("perfumes", "Vanilla Noir Perfume", "perfume", "#6b4aa0", "VANILLA NOIR", "Eau de Parfum", shape='cube',cap='#1f1730'),
]


# --------------------------------------------------------------------- scenes
def scene(section, parts, W=900, H=700, name="scene"):
    """parts: list of (kind-spec, x, y, scale) drawn back-to-front."""
    DEFS.clear()
    inner = backdrop(section, W, H)
    for spec, x, y, s in parts:
        inner += f'<g transform="translate({x},{y}) scale({s})">{DRAW[spec["kind"]](spec)}</g>'
    inner += f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    inner += f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".16"/>'
    return svg_wrap(inner, W, H)


def find(name):
    return next(p for p in CAT if p["name"] == name)


def build_scenes():
    out = {}
    out["hero-main"] = scene("perfumes", [
        (find("Janan Intense Perfume"), 150, 600, 1.05),
        (find("Face Serum Set"), 420, 610, 1.0),
        (find("Huda Pink Fly Lipstick"), 660, 610, 1.15),
    ], 800, 700)
    out["cat-makeup"] = scene("makeup", [
        (find("MAC Red Matte Lipstick"), 230, 600, 1.2),
        (find("Huda Pink Fly Lipstick"), 470, 600, 1.2),
        (find("Miss Rose Beige 1 Foundation"), 690, 600, 1.1),
    ], 900, 700)
    out["cat-skincare"] = scene("skincare", [
        (find("Skincare Essentials Set"), 450, 610, 1.5),
    ], 900, 700)
    out["cat-haircare"] = scene("haircare", [
        (find("Tresemme Shampoo"), 280, 610, 1.2),
        (find("Coconut Hair Oil"), 640, 610, 1.2),
        (find("Sunsilk Shampoo"), 460, 640, 1.0),
    ], 900, 700)
    out["cat-perfume"] = scene("perfumes", [
        (find("Dior Perfume"), 250, 610, 1.25),
        (find("Janan Intense Perfume"), 470, 610, 1.25),
        (find("Zara Perfume"), 690, 610, 1.2),
    ], 900, 700)
    out["journey-main"] = scene("skincare", [
        (find("Face Serum Set"), 280, 600, 1.4),
        (find("Cleansing Face Mask"), 560, 600, 1.2),
    ], 760, 700)
    return out


def main():
    mapping = {}
    for spec in CAT:
        slug = slugify(spec["name"])
        write(os.path.join(OUT_PRODUCTS, slug + ".svg"), render_product(spec))
        mapping[spec["name"]] = f"assets/products/{slug}.svg"
    for key, text in build_scenes().items():
        write(os.path.join(OUT_SCENES, key + ".svg"), text)
    write(os.path.join(ROOT, "tools", "image_map.json"), json.dumps(mapping, indent=2))
    print(f"wrote {len(mapping)} product images and {len(build_scenes())} scenes")


if __name__ == "__main__":
    main()
