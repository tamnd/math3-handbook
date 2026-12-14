"""Helpers for the figures of S1 Numbers to 100. The name starts with _, so it is not a figure.

Each helper gives a piece of TikZ code (a string) in centimetres. A figure program adds the pieces and returns them
from tikz(). Every object is drawn at a computed place, so a picture of 7 apples has exactly 7 apples: the helpers
that draw a group take the number and place the objects from it.

Colours: only ink, muted and accent, with tints of accent for fills. Two kinds of counters differ in fill and in
outline (a full accent fill against a white fill with a ring), so the picture reads in grey.
"""

from __future__ import annotations

import math

LINE = "line width=0.8pt"
THIN = "line width=0.5pt"


def scaled(body: str, s: float) -> str:
    """Draw the body at s times its size. Places and sizes grow; line widths and fonts stay, so the figure is drawn
    at its print size and every figure of the book has the same line weights."""
    return f"\\begin{{scope}}[scale={f(s)}]\n{body}\\end{{scope}}\n"


def f(x: float) -> str:
    """A number for TikZ: at most 3 decimals, no trailing zeros."""
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pt(x: float, y: float) -> str:
    return f"({f(x)},{f(y)})"


def text(x: float, y: float, s: str, size: str = "\\normalsize", anchor: str = "center", color: str = "ink",
         sans: bool = False, extra: str = "") -> str:
    fam = "\\sffamily" if sans else ""
    opts = f"anchor={anchor},text={color},inner sep=1pt" + (f",{extra}" if extra else "")
    return f"\\node[{opts}] at {pt(x, y)} {{{fam}{size} {s}}};\n"


# ---------------------------------------------------------------- counters and small objects

def counter(x: float, y: float, r: float = 0.28, kind: int = 1) -> str:
    """A round counter. kind 1: full accent fill; kind 2: white with a thick ring and a dot; kind 0: an empty
    place (dashed circle)."""
    if kind == 1:
        return f"\\fill[accent!80,draw=ink,{THIN}] {pt(x, y)} circle ({f(r)});\n"
    if kind == 2:
        return (f"\\fill[white,draw=ink,line width=1.1pt] {pt(x, y)} circle ({f(r)});\n"
                f"\\fill[ink] {pt(x, y)} circle ({f(r * 0.22)});\n")
    return f"\\draw[muted,{THIN},dash pattern=on 1.5pt off 1.5pt] {pt(x, y)} circle ({f(r)});\n"


def apple(x: float, y: float, s: float = 1.0, fill: str = "accent!70") -> str:
    r = 0.34 * s
    return (f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y + r * 0.62)} .. controls {pt(x + r * 0.5, y + r * 1.05)} and "
            f"{pt(x + r * 1.15, y + r * 0.75)} .. {pt(x + r, y)} .. controls {pt(x + r * 0.9, y - r * 0.75)} and "
            f"{pt(x + r * 0.35, y - r * 0.95)} .. {pt(x, y - r * 0.8)} .. controls {pt(x - r * 0.35, y - r * 0.95)} and "
            f"{pt(x - r * 0.9, y - r * 0.75)} .. {pt(x - r, y)} .. controls {pt(x - r * 1.15, y + r * 0.75)} and "
            f"{pt(x - r * 0.5, y + r * 1.05)} .. cycle;\n"
            f"\\fill[white,opacity=0.55] {pt(x - r * 0.45, y + r * 0.3)} ellipse ({f(r * 0.13)} and {f(r * 0.22)});\n"
            f"\\draw[ink,line width=1pt] {pt(x, y + r * 0.6)} -- {pt(x + r * 0.1, y + r * 1.05)};\n"
            f"\\fill[muted!60,draw=ink,{THIN},rotate around={{30:{pt(x + r * 0.38, y + r * 0.98)}}}] "
            f"{pt(x + r * 0.38, y + r * 0.98)} ellipse ({f(r * 0.28)} and {f(r * 0.12)});\n")


def star(x: float, y: float, s: float = 1.0, fill: str = "accent!60") -> str:
    R, r = 0.36 * s, 0.15 * s
    pts = []
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rad = R if k % 2 == 0 else r
        pts.append(pt(x + rad * math.cos(a), y + rad * math.sin(a)))
    return f"\\fill[{fill},draw=ink,{THIN},line join=round] " + " -- ".join(pts) + " -- cycle;\n"


def fish(x: float, y: float, s: float = 1.0, fill: str = "accent!45", left: bool = False) -> str:
    d = -1 if left else 1
    w, h = 0.42 * s, 0.24 * s
    tail = [pt(x - d * w * 0.85, y), pt(x - d * w * 1.35, y + h * 0.8), pt(x - d * w * 1.35, y - h * 0.8)]
    return (f"\\fill[{fill},draw=ink,{THIN},line join=round] " + " -- ".join(tail) + " -- cycle;\n"
            f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y)} ellipse ({f(w)} and {f(h)});\n"
            f"\\fill[ink] {pt(x + d * w * 0.55, y + h * 0.2)} circle ({f(0.035 * s)});\n")


def car(x: float, y: float, s: float = 1.0, fill: str = "accent!55") -> str:
    w, h = 0.55 * s, 0.2 * s
    return (f"\\fill[{fill},draw=ink,{THIN},rounded corners=1.5pt] {pt(x - w, y - h * 0.2)} rectangle "
            f"{pt(x + w, y + h)};\n"
            f"\\fill[{fill},draw=ink,{THIN},rounded corners=1.5pt] {pt(x - w * 0.5, y + h)} -- "
            f"{pt(x - w * 0.3, y + h * 2.1)} -- {pt(x + w * 0.35, y + h * 2.1)} -- {pt(x + w * 0.6, y + h)} -- cycle;\n"
            f"\\fill[white,draw=ink,{THIN}] {pt(x - w * 0.22, y + h * 1.2)} rectangle {pt(x + w * 0.02, y + h * 1.85)};\n"
            f"\\fill[white,draw=ink,{THIN}] {pt(x + w * 0.12, y + h * 1.2)} rectangle {pt(x + w * 0.4, y + h * 1.85)};\n"
            f"\\fill[ink] {pt(x - w * 0.55, y - h * 0.2)} circle ({f(0.13 * s)});\n"
            f"\\fill[ink] {pt(x + w * 0.55, y - h * 0.2)} circle ({f(0.13 * s)});\n"
            f"\\fill[white] {pt(x - w * 0.55, y - h * 0.2)} circle ({f(0.05 * s)});\n"
            f"\\fill[white] {pt(x + w * 0.55, y - h * 0.2)} circle ({f(0.05 * s)});\n")


def balloon(x: float, y: float, s: float = 1.0, fill: str = "accent!60") -> str:
    """A balloon with its centre at (x, y) and a string that hangs down."""
    rx, ry = 0.28 * s, 0.35 * s
    return (f"\\draw[ink,{THIN}] {pt(x, y - ry - 0.06 * s)} .. controls {pt(x - 0.15 * s, y - ry - 0.35 * s)} and "
            f"{pt(x + 0.15 * s, y - ry - 0.55 * s)} .. {pt(x, y - ry - 0.9 * s)};\n"
            f"\\fill[{fill},draw=ink,{THIN}] {pt(x - 0.06 * s, y - ry - 0.08 * s)} -- {pt(x + 0.06 * s, y - ry - 0.08 * s)} "
            f"-- {pt(x, y - ry + 0.02 * s)} -- cycle;\n"
            f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y)} ellipse ({f(rx)} and {f(ry)});\n"
            f"\\fill[white,opacity=0.7] {pt(x - rx * 0.4, y + ry * 0.35)} ellipse ({f(rx * 0.15)} and {f(ry * 0.22)});\n")


def flower(x: float, y: float, s: float = 1.0, fill: str = "accent!40") -> str:
    out = f"\\draw[muted,line width=1pt] {pt(x, y)} -- {pt(x, y - 0.6 * s)};\n"
    for k in range(5):
        a = math.pi / 2 + k * 2 * math.pi / 5
        out += f"\\fill[{fill},draw=ink,{THIN}] {pt(x + 0.17 * s * math.cos(a), y + 0.17 * s * math.sin(a))} circle ({f(0.12 * s)});\n"
    out += f"\\fill[accent!85!ink,draw=ink,{THIN}] {pt(x, y)} circle ({f(0.09 * s)});\n"
    return out


def cookie(x: float, y: float, s: float = 1.0) -> str:
    r = 0.3 * s
    out = f"\\fill[accent!25,draw=ink,{THIN}] {pt(x, y)} circle ({f(r)});\n"
    for dx, dy in ((-0.4, 0.3), (0.35, 0.35), (0.05, -0.05), (-0.3, -0.4), (0.4, -0.3)):
        out += f"\\fill[ink] {pt(x + dx * r, y + dy * r)} circle ({f(0.06 * s)});\n"
    return out


def cup(x: float, y: float, s: float = 1.0, fill: str = "accent!35") -> str:
    """A cup that stands on (x, y)."""
    w, h = 0.28 * s, 0.6 * s
    return (f"\\draw[ink,line width=1.2pt] {pt(x + w * 0.95, y + h * 0.75)} arc (90:-90:{f(0.13 * s)});\n"
            f"\\fill[{fill},draw=ink,{THIN},line join=round] {pt(x - w, y + h)} -- {pt(x + w, y + h)} -- "
            f"{pt(x + w * 0.8, y)} -- {pt(x - w * 0.8, y)} -- cycle;\n")


def person(x: float, y: float, s: float = 1.0, fill: str = "accent!30") -> str:
    """A child, standing on (x, y): a round head and a body."""
    return (f"\\fill[{fill},draw=ink,{THIN}] {pt(x - 0.3 * s, y)} -- {pt(x - 0.3 * s, y + 0.35 * s)} "
            f"arc (180:0:{f(0.3 * s)}) -- {pt(x + 0.3 * s, y)} -- cycle;\n"
            f"\\fill[white,draw=ink,{THIN}] {pt(x, y + 0.92 * s)} circle ({f(0.25 * s)});\n"
            f"\\fill[ink] {pt(x - 0.08 * s, y + 0.95 * s)} circle ({f(0.025 * s)});\n"
            f"\\fill[ink] {pt(x + 0.08 * s, y + 0.95 * s)} circle ({f(0.025 * s)});\n"
            f"\\draw[ink,{THIN}] {pt(x - 0.08 * s, y + 0.84 * s)} arc (200:340:{f(0.085 * s)});\n")


def bird(x: float, y: float, s: float = 1.0, fill: str = "accent!40", left: bool = False) -> str:
    d = -1 if left else 1
    return (f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y)} ellipse ({f(0.32 * s)} and {f(0.2 * s)});\n"
            f"\\fill[{fill},draw=ink,{THIN}] {pt(x + d * 0.28 * s, y + 0.2 * s)} circle ({f(0.13 * s)});\n"
            f"\\fill[ink] {pt(x + d * 0.32 * s, y + 0.23 * s)} circle ({f(0.025 * s)});\n"
            f"\\fill[muted,draw=ink,{THIN}] {pt(x + d * 0.4 * s, y + 0.22 * s)} -- {pt(x + d * 0.55 * s, y + 0.17 * s)} -- "
            f"{pt(x + d * 0.4 * s, y + 0.13 * s)} -- cycle;\n"
            f"\\draw[ink,{THIN}] {pt(x - d * 0.1 * s, y + 0.02 * s)} .. controls {pt(x - d * 0.02 * s, y - 0.12 * s)} "
            f"and {pt(x + d * 0.12 * s, y - 0.08 * s)} .. {pt(x + d * 0.14 * s, y + 0.02 * s)};\n")


def egg(x: float, y: float, s: float = 1.0, fill: str = "white") -> str:
    return f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y)} ellipse ({f(0.2 * s)} and {f(0.27 * s)});\n"


def button(x: float, y: float, s: float = 1.0, fill: str = "accent!50") -> str:
    r = 0.25 * s
    out = f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y)} circle ({f(r)});\n"
    for dx in (-1, 1):
        for dy in (-1, 1):
            out += f"\\fill[white,draw=ink,line width=0.3pt] {pt(x + dx * r * 0.3, y + dy * r * 0.3)} circle ({f(r * 0.13)});\n"
    return out


def darker(fill: str, p: int = 78) -> str:
    """A darker tint of a fill, for the side of a cube or a shadow."""
    return f"{fill}!white!{p}!ink" if fill.count("!") == 1 else f"{fill}!{p}!ink"


def block(x: float, y: float, a: float = 0.5, fill: str = "accent!35") -> str:
    """A unit cube seen from the front, with its lower left corner at (x, y)."""
    d = a * 0.25
    side = darker(fill)
    return (f"\\fill[{fill},draw=ink,{THIN},line join=round] {pt(x, y + a)} -- {pt(x + d, y + a + d)} -- "
            f"{pt(x + a + d, y + a + d)} -- {pt(x + a, y + a)} -- cycle;\n"
            f"\\fill[{side},draw=ink,{THIN},line join=round] {pt(x + a, y)} -- {pt(x + a + d, y + d)} -- "
            f"{pt(x + a + d, y + a + d)} -- {pt(x + a, y + a)} -- cycle;\n"
            f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y)} rectangle {pt(x + a, y + a)};\n")


def tower(x: float, y: float, n: int, a: float = 0.4, fill: str = "accent!35") -> str:
    """n unit cubes stacked from (x, y) upward."""
    cubes = [block(x, y + k * a, a, fill) for k in range(n)]
    check_count("cubes in the tower", len(cubes), n)
    return "".join(cubes)


def stick(x: float, y: float, h: float = 1.6, w: float = 0.09, fill: str = "accent!45") -> str:
    """A counting stick: lower end at (x, y)."""
    return f"\\fill[{fill},draw=ink,line width=0.4pt,rounded corners=0.6pt] {pt(x - w / 2, y)} rectangle {pt(x + w / 2, y + h)};\n"


def bundle(x: float, y: float, h: float = 1.6, fill: str = "accent!45") -> str:
    """A bundle of exactly ten sticks with a band, centred on x, lower end at y. Width about 0.85."""
    out = ""
    w = 0.085
    for k in range(10):
        out += stick(x + (k - 4.5) * w, y, h, w, fill)
    out += f"\\fill[ink] {pt(x - 5 * w - 0.03, y + h * 0.45)} rectangle {pt(x + 5 * w + 0.03, y + h * 0.55)};\n"
    return out


def die(x: float, y: float, n: int, a: float = 0.8, fill: str = "white") -> str:
    """A die face with n pips (1 to 6), centred at (x, y)."""
    out = f"\\fill[{fill},draw=ink,{LINE},rounded corners=2pt] {pt(x - a / 2, y - a / 2)} rectangle {pt(x + a / 2, y + a / 2)};\n"
    q = a * 0.27
    spots = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)],
             5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}[n]
    check_count("pips", len(spots), n)
    for dx, dy in spots:
        out += f"\\fill[ink] {pt(x + dx * q, y + dy * q)} circle ({f(a * 0.085)});\n"
    return out


def domino(x: float, y: float, a: int, b: int, s: float = 0.7, vertical: bool = False) -> str:
    """A domino with a and b pips (0 to 6), centred at (x, y)."""
    out = ""
    if vertical:
        out += f"\\fill[white,draw=ink,{LINE},rounded corners=2pt] {pt(x - s / 2, y - s)} rectangle {pt(x + s / 2, y + s)};\n"
        out += f"\\draw[ink,{THIN}] {pt(x - s * 0.4, y)} -- {pt(x + s * 0.4, y)};\n"
        centres = [(x, y + s / 2), (x, y - s / 2)]
    else:
        out += f"\\fill[white,draw=ink,{LINE},rounded corners=2pt] {pt(x - s, y - s / 2)} rectangle {pt(x + s, y + s / 2)};\n"
        out += f"\\draw[ink,{THIN}] {pt(x, y - s * 0.4)} -- {pt(x, y + s * 0.4)};\n"
        centres = [(x - s / 2, y), (x + s / 2, y)]
    q = s * 0.26
    spots = {0: [], 1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)],
             4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)],
             6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}
    for (cx, cy), n in zip(centres, (a, b)):
        check_count("pips on a half of the domino", len(spots[n]), n)
        for dx, dy in spots[n]:
            out += f"\\fill[ink] {pt(cx + dx * q, cy + dy * q)} circle ({f(s * 0.075)});\n"
    return out


def card(x: float, y: float, label: str, w: float = 0.9, h: float = 1.2, size: str = "\\Large",
         fill: str = "white") -> str:
    """A number card centred at (x, y)."""
    return (f"\\fill[{fill},draw=ink,{LINE},rounded corners=3pt] {pt(x - w / 2, y - h / 2)} rectangle {pt(x + w / 2, y + h / 2)};\n"
            + text(x, y, label, size))


def tally_strokes(n: int, h: float = 0.6, gap: float = 0.14):
    """The strokes of n tally marks from (0, 0): a list of (x1, y1, x2, y2, cross). Groups of five: four upright
    strokes and a fifth across them. The number of strokes is checked against n."""
    out, cx, left = [], 0.0, n
    while left > 0:
        g = min(5, left)
        for k in range(min(g, 4)):
            out.append((cx + k * gap, 0.0, cx + k * gap, h, False))
        if g == 5:
            out.append((cx - gap * 0.6, h * 0.15, cx + 3 * gap + gap * 0.6, h * 0.85, True))
        cx += 4 * gap + gap * 1.8
        left -= g
    check_count("tally marks", len(out), n)
    return out


def tally(x: float, y: float, n: int, h: float = 0.6, gap: float = 0.14, width: float = 1.6) -> str:
    """n tally marks from (x, y), drawn from tally_strokes(n). The width is tally_width(n)."""
    out = ""
    for x1, y1, x2, y2, cross in tally_strokes(n, h, gap):
        col, w = ("accent", width + 0.2) if cross else ("ink", width)
        out += f"\\draw[{col},line width={f(w)}pt,line cap=round] {pt(x + x1, y + y1)} -- {pt(x + x2, y + y2)};\n"
    return out


def tally_width(n: int, gap: float = 0.14) -> float:
    groups = (n + 4) // 5
    return groups * (4 * gap + gap * 1.8) - gap * 1.8 - gap


# ---------------------------------------------------------------- frames, lines and charts

def ten_frame(x: float, y: float, a: int, b: int = 0, cell: float = 0.6, label: str = "") -> str:
    """A ten frame (2 rows of 5) with its lower left corner at (x, y): the first a places hold counters of kind 1,
    the next b places counters of kind 2. Places fill the top row first, left to right."""
    assert 0 <= a + b <= 10
    out = f"\\fill[white] {pt(x, y)} rectangle {pt(x + 5 * cell, y + 2 * cell)};\n"
    drawn = 0
    for k in range(10):
        r, c = divmod(k, 5)
        cx, cy = x + (c + 0.5) * cell, y + (1.5 - r) * cell
        if k < a + b:
            out += counter(cx, cy, cell * 0.36, 1 if k < a else 2)
            drawn += 1
    check_count("counters in the ten frame", drawn, a + b)
    for i in range(6):
        out += f"\\draw[ink,{THIN}] {pt(x + i * cell, y)} -- {pt(x + i * cell, y + 2 * cell)};\n"
    for j in range(3):
        out += f"\\draw[ink,{THIN}] {pt(x, y + j * cell)} -- {pt(x + 5 * cell, y + j * cell)};\n"
    out += f"\\draw[ink,line width=1.1pt] {pt(x, y)} rectangle {pt(x + 5 * cell, y + 2 * cell)};\n"
    if label:
        out += text(x + 2.5 * cell, y - 0.35, label, "\\large")
    return out


def number_line(x0: float, y: float, a: int, b: int, step: float, labels=None, every: int = 1, size: str = "\\small",
                tick: float = 0.15, arrow: bool = True, highlight=()) -> str:
    """A number line from a to b; the number n sits at x0 + (n - a) * step. labels: which numbers get a label
    (default: every `every`). highlight: numbers drawn with a dot."""
    xa, xb = x0 - 0.3 * step, x0 + (b - a) * step + 0.3 * step
    tip = "-{Stealth[length=5pt]}" if arrow else ""
    out = f"\\draw[ink,line width=0.9pt,{tip}] {pt(xa, y)} -- {pt(xb + (0.25 if arrow else 0), y)};\n" if arrow else \
        f"\\draw[ink,line width=0.9pt] {pt(xa, y)} -- {pt(xb, y)};\n"
    for n in range(a, b + 1):
        x = x0 + (n - a) * step
        big = n % 10 == 0 or n % 5 == 0
        t = tick * (1.4 if big and (b - a) > 12 else 1)
        out += f"\\draw[ink,line width=0.7pt] {pt(x, y - t)} -- {pt(x, y + t)};\n"
        show = (n in labels) if labels is not None else ((n - a) % every == 0)
        if show:
            out += text(x, y - t - 0.08, str(n), size, anchor="north")
    for n in highlight:
        out += f"\\fill[accent,draw=ink,{THIN}] {pt(x0 + (n - a) * step, y)} circle (0.11);\n"
    return out


def nl_x(x0: float, a: int, n: float, step: float) -> float:
    return x0 + (n - a) * step


def hop(x1: float, x2: float, y: float, h: float = 0.5, label: str = "", color: str = "accent",
        size: str = "\\small", below: bool = False) -> str:
    """A jump on a number line from x1 to x2 at height y, as an arc with an arrow head."""
    d = -1 if below else 1
    mx = (x1 + x2) / 2
    out = (f"\\draw[{color},line width=1.1pt,-{{Stealth[length=4pt]}}] {pt(x1, y + d * 0.05)} .. controls "
           f"{pt(x1 + (x2 - x1) * 0.15, y + d * h)} and {pt(x2 - (x2 - x1) * 0.15, y + d * h)} .. {pt(x2, y + d * 0.05)};\n")
    if label:
        out += text(mx, y + d * (h * 0.78 + 0.05), label, size, anchor="south" if d > 0 else "north", color="ink")
    return out


def hundred_chart(x: float, y: float, cell: float = 0.55, fill=None, mark=None, hide=(), start: int = 1,
                  rows: int = 10, size: str = "\\footnotesize") -> str:
    """A hundred chart with its top left corner at (x, y). fill: {number: tint}; mark: numbers with a ring;
    hide: numbers left blank."""
    fill = fill or {}
    mark = mark or ()
    out = ""
    for k in range(rows * 10):
        n = start + k
        r, c = divmod(k, 10)
        x0, y0 = x + c * cell, y - (r + 1) * cell
        if n in fill:
            out += f"\\fill[{fill[n]}] {pt(x0, y0)} rectangle {pt(x0 + cell, y0 + cell)};\n"
        if n not in hide:
            out += text(x0 + cell / 2, y0 + cell / 2, str(n), size)
        if n in mark:
            out += f"\\draw[ink,line width=1pt] {pt(x0 + cell / 2, y0 + cell / 2)} circle ({f(cell * 0.44)});\n"
    for i in range(11):
        out += f"\\draw[ink,{THIN}] {pt(x + i * cell, y)} -- {pt(x + i * cell, y - rows * cell)};\n"
    for j in range(rows + 1):
        out += f"\\draw[ink,{THIN}] {pt(x, y - j * cell)} -- {pt(x + 10 * cell, y - j * cell)};\n"
    return out


def bond(x: float, y: float, whole: str, a: str, b: str, r: float = 0.45, dx: float = 1.1, dy: float = 1.3,
         size: str = "\\Large") -> str:
    """A number bond: the whole at the top (x, y), the parts below left and right."""
    out = f"\\draw[ink,line width=1pt] {pt(x, y)} -- {pt(x - dx, y - dy)};\n\\draw[ink,line width=1pt] {pt(x, y)} -- {pt(x + dx, y - dy)};\n"
    out += f"\\fill[accent!25,draw=ink,line width=1pt] {pt(x, y)} circle ({f(r)});\n"
    out += f"\\fill[white,draw=ink,line width=1pt] {pt(x - dx, y - dy)} circle ({f(r)});\n"
    out += f"\\fill[white,draw=ink,line width=1pt] {pt(x + dx, y - dy)} circle ({f(r)});\n"
    out += text(x, y, whole, size) + text(x - dx, y - dy, a, size) + text(x + dx, y - dy, b, size)
    return out


def clock(x: float, y: float, hour: float, minute: int, r: float = 1.3, numbers: bool = True,
          size: str = "\\small") -> str:
    """A clock face at (x, y) that shows hour:minute. The hour hand moves with the minutes, as on a real clock."""
    out = f"\\fill[white,draw=ink,line width=1.4pt] {pt(x, y)} circle ({f(r)});\n"
    for k in range(60):
        a = math.pi / 2 - k * math.pi / 30
        t = 0.12 if k % 5 == 0 else 0.05
        w = "0.8pt" if k % 5 == 0 else "0.3pt"
        out += (f"\\draw[ink,line width={w}] {pt(x + (r - 0.04) * math.cos(a), y + (r - 0.04) * math.sin(a))} -- "
                f"{pt(x + (r - 0.04 - t * r / 1.3) * math.cos(a), y + (r - 0.04 - t * r / 1.3) * math.sin(a))};\n")
    if numbers:
        for k in range(1, 13):
            a = math.pi / 2 - k * math.pi / 6
            out += text(x + r * 0.74 * math.cos(a), y + r * 0.74 * math.sin(a), str(k), size)
    hpos = (hour % 12) + minute / 60
    ha = math.pi / 2 - hpos * math.pi / 6
    ma = math.pi / 2 - minute * math.pi / 30
    out += (f"\\draw[ink,line width=2.6pt,line cap=round] {pt(x, y)} -- "
            f"{pt(x + r * 0.4 * math.cos(ha), y + r * 0.4 * math.sin(ha))};\n")
    out += (f"\\draw[accent,line width=1.5pt,line cap=round] {pt(x, y)} -- "
            f"{pt(x + r * 0.6 * math.cos(ma), y + r * 0.6 * math.sin(ma))};\n")
    out += f"\\fill[ink] {pt(x, y)} circle ({f(r * 0.06)});\n"
    return out


def pencil(x: float, y: float, length: float, h: float = 0.32, fill: str = "accent!45") -> str:
    """A pencil lying from x (its end) to x + length (its tip), centred on y."""
    tip = min(0.45, length * 0.25)
    body = length - tip
    return (f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y - h / 2)} rectangle {pt(x + body, y + h / 2)};\n"
            f"\\fill[accent!10,draw=ink,{THIN},line join=round] {pt(x + body, y - h / 2)} -- {pt(x + length, y)} -- "
            f"{pt(x + body, y + h / 2)} -- cycle;\n"
            f"\\fill[ink] {pt(x + length - tip * 0.3, y - h * 0.15)} -- {pt(x + length, y)} -- "
            f"{pt(x + length - tip * 0.3, y + h * 0.15)} -- cycle;\n"
            f"\\fill[muted!50,draw=ink,{THIN}] {pt(x - 0.12, y - h / 2)} rectangle {pt(x, y + h / 2)};\n")


def ribbon(x: float, y: float, length: float, h: float = 0.25, fill: str = "accent!45") -> str:
    return f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y - h / 2)} rectangle {pt(x + length, y + h / 2)};\n"


def scatter(n: int, x0: float, y0: float, w: float, h: float, gap: float, seed: int = 1, gy: float = 0):
    """n places in the box [x0, x0 + w] x [y0, y0 + h] that look loose but never touch, from a fixed seed. The box is
    cut into cells at least gap wide and gy high (gy = gap when not given); n cells are chosen and each place moves a
    little inside its cell. The picture of a messy group must hold exactly n objects, so the function checks the
    number it gives."""
    import random
    gy = gy or gap
    rng = random.Random(seed)
    cols, rows = int(w / gap) + 1, int(h / gy) + 1
    if cols * rows < n:
        raise ValueError(f"cannot place {n} objects in {cols} x {rows} cells; make the box larger or the gap smaller")
    cw = w / (cols - 1) if cols > 1 else 0
    ch = h / (rows - 1) if rows > 1 else 0
    cells = rng.sample([(c, r) for c in range(cols) for r in range(rows)], n)
    got = []
    for c, r in cells:
        jx = (rng.random() - 0.5) * (cw - gap * 0.85 + 0.25 * gap) * 0.5
        jy = (rng.random() - 0.5) * (ch - gy * 0.85 + 0.25 * gy) * 0.5
        got.append((x0 + c * cw + jx, y0 + r * ch + jy))
    if len(got) != n:
        raise ValueError(f"placed {len(got)} objects, not {n}")
    return got


def row(n: int, x0: float, y: float, step: float):
    return [(x0 + k * step, y) for k in range(n)]


def frame_box(x0: float, y0: float, x1: float, y1: float, color: str = "muted", dash: bool = False,
              width: str = "0.6pt", fill: str = "") -> str:
    opt = f"{color},line width={width},rounded corners=4pt" + (",dash pattern=on 3pt off 2pt" if dash else "")
    if fill:
        return f"\\filldraw[{opt},fill={fill}] {pt(x0, y0)} rectangle {pt(x1, y1)};\n"
    return f"\\draw[{opt}] {pt(x0, y0)} rectangle {pt(x1, y1)};\n"


def check_count(name: str, got: int, want: int):
    """Stop the figure when a group does not have the number that the text says."""
    if got != want:
        raise ValueError(f"{name}: the picture has {got} objects, the text says {want}")


def bubble(x: float, y: float, s: str, tx: float, ty: float, w: float = 1.0, h: float = 0.8,
           size: str = "\\LARGE") -> str:
    """A speech bubble centred at (x, y) with a tail that points to (tx, ty)."""
    bx = x + (0.2 if tx > x else -0.2)
    by = y - h / 2 if ty < y else y + h / 2
    return (f"\\fill[white,draw=ink,{LINE}] {pt(bx - 0.15, by)} -- {pt(tx, ty)} -- {pt(bx + 0.15, by)} -- cycle;\n"
            f"\\fill[white,draw=ink,{LINE},rounded corners=6pt] {pt(x - w / 2, y - h / 2)} rectangle {pt(x + w / 2, y + h / 2)};\n"
            f"\\fill[white] {pt(bx - 0.13, by + (0.03 if ty < y else -0.03))} rectangle {pt(bx + 0.13, by + (0.06 if ty < y else -0.06))};\n"
            + text(x, y, s, size))


def bowl(x: float, y: float, w: float, h: float, fill: str = "accent!12") -> str:
    """A bowl seen from the side: the rim is at height y, centred on x."""
    return (f"\\fill[{fill},draw=ink,{LINE}] {pt(x - w / 2, y)} arc (180:360:{f(w / 2)} and {f(h)}) -- cycle;\n"
            f"\\draw[ink,{LINE}] {pt(x - w * 0.18, y - h)} -- {pt(x - w * 0.22, y - h - 0.15)} -- "
            f"{pt(x + w * 0.22, y - h - 0.15)} -- {pt(x + w * 0.18, y - h)};\n")


def dish(x: float, y: float, rx: float, ry: float, fill: str = "accent!10") -> str:
    """A flat dish seen from above, centred at (x, y)."""
    return (f"\\fill[{fill},draw=ink,{LINE}] {pt(x, y)} ellipse ({f(rx)} and {f(ry)});\n"
            f"\\draw[muted,{THIN}] {pt(x, y)} ellipse ({f(rx * 0.85)} and {f(ry * 0.8)});\n")


def tag(x: float, y: float, s: str, size: str = "\\small", fill: str = "white", r: float = 0.19) -> str:
    """A small round label with a number or a word."""
    return (f"\\fill[{fill},draw=ink,line width=0.6pt] {pt(x, y)} circle ({f(r)});\n" + text(x, y, s, size, sans=True))


def arrow(x1: float, y1: float, x2: float, y2: float, color: str = "ink", width: str = "1pt", bend: float = 0) -> str:
    if bend:
        return (f"\\draw[{color},line width={width},-{{Stealth[length=6pt]}}] {pt(x1, y1)} to[bend left={f(bend)}] "
                f"{pt(x2, y2)};\n")
    return f"\\draw[{color},line width={width},-{{Stealth[length=6pt]}}] {pt(x1, y1)} -- {pt(x2, y2)};\n"


def panel(x0: float, y0: float, x1: float, y1: float, label: str = "") -> str:
    """A frame round one part of a figure, with a letter such as (a) at its top left corner."""
    out = f"\\draw[muted,line width=0.6pt,rounded corners=5pt] {pt(x0, y0)} rectangle {pt(x1, y1)};\n"
    if label:
        out += text(x0 + 0.1, y1 - 0.1, label, "\\normalsize", anchor="north west")
    return out


def frog(x: float, y: float, s: float = 1.0, fill: str = "accent!45") -> str:
    """A frog sitting with its feet on (x, y), seen from the front."""
    o = ""
    for d in (-1, 1):
        o += (f"\\fill[{fill},draw=ink,{THIN}] {pt(x + d * 0.22 * s, y + 0.08 * s)} ellipse "
              f"({f(0.16 * s)} and {f(0.08 * s)});\n")
    o += f"\\fill[{fill},draw=ink,{THIN}] {pt(x, y + 0.3 * s)} ellipse ({f(0.3 * s)} and {f(0.24 * s)});\n"
    for d in (-1, 1):
        o += (f"\\fill[white,draw=ink,{THIN}] {pt(x + d * 0.14 * s, y + 0.53 * s)} circle ({f(0.09 * s)});\n"
              f"\\fill[ink] {pt(x + d * 0.14 * s, y + 0.54 * s)} circle ({f(0.04 * s)});\n")
    o += f"\\draw[ink,{THIN}] {pt(x - 0.12 * s, y + 0.3 * s)} arc (200:340:{f(0.13 * s)});\n"
    return o


def egg_box(x: float, y: float, eggs: int, cell: float = 0.7, fill: str = "white", second: int = 0) -> str:
    """A box with 2 rows of 5 cups, lower left corner at (x, y). The first `eggs` cups hold eggs, top row first;
    the next `second` cups hold eggs with a darker shell."""
    assert eggs + second <= 10
    o = (f"\\fill[accent!18,draw=ink,{LINE},rounded corners=4pt] {pt(x, y)} rectangle "
         f"{pt(x + 5 * cell + 0.2, y + 2 * cell + 0.2)};\n")
    drawn = 0
    for k in range(10):
        r, c = divmod(k, 5)
        cx, cy = x + 0.1 + (c + 0.5) * cell, y + 0.1 + (1.5 - r) * cell
        o += f"\\fill[accent!8,draw=ink,{THIN}] {pt(cx, cy)} circle ({f(cell * 0.4)});\n"
        if k < eggs + second:
            o += egg(cx, cy, cell * 1.25, fill if k < eggs else "accent!45")
            drawn += 1
    check_count("eggs in the box", drawn, eggs + second)
    return o


# ---------------------------------------------------------------- added for Chapters 3 and 4

def straw(x: float, y: float, h: float = 1.3, w: float = 0.18, fill: str = "accent!25") -> str:
    """A drinking straw standing on (x, y), with a bend near the top and two stripes."""
    k = h * 0.78
    o = (f"\\fill[{fill},draw=ink,{THIN},rounded corners=1pt] {pt(x - w / 2, y)} rectangle {pt(x + w / 2, y + k)};\n"
         f"\\fill[{fill},draw=ink,{THIN},rounded corners=1pt] {pt(x - w / 2, y + k)} -- {pt(x + w / 2 + (h - k) * 0.7, y + h)} -- "
         f"{pt(x + w * 1.5 + (h - k) * 0.7, y + h - w * 0.8)} -- {pt(x + w / 2, y + k - w * 0.6)} -- cycle;\n")
    for t in (0.3, 0.55):
        o += f"\\draw[accent,line width=1.4pt] {pt(x - w / 2 + 0.02, y + k * t)} -- {pt(x + w / 2 - 0.02, y + k * t + 0.12)};\n"
    return o


def crayon(x: float, y: float, length: float = 1.6, w: float = 0.32, angle: float = 90, fill: str = "accent!55") -> str:
    """A crayon whose flat end is at (x, y), pointing in the direction angle (degrees)."""
    tip = w * 1.1
    body = length - tip
    return (f"\\begin{{scope}}[shift={{{pt(x, y)}}},rotate={f(angle)}]\n"
            f"\\fill[{fill},draw=ink,{THIN},rounded corners=0.8pt] (0,{f(-w / 2)}) rectangle ({f(body)},{f(w / 2)});\n"
            f"\\fill[white,draw=ink,{THIN}] ({f(body * 0.25)},{f(-w / 2)}) rectangle ({f(body * 0.75)},{f(w / 2)});\n"
            f"\\fill[{fill},draw=ink,{THIN},line join=round] ({f(body)},{f(-w / 2)}) -- ({f(length)},0) -- ({f(body)},{f(w / 2)}) -- cycle;\n"
            f"\\end{{scope}}\n")


def match_line(x1: float, y1: float, x2: float, y2: float, color: str = "muted") -> str:
    """A thin line that matches one thing to one thing."""
    return f"\\draw[{color},line width=0.8pt] {pt(x1, y1)} -- {pt(x2, y2)};\n"


def ring(x: float, y: float, r: float, color: str = "accent") -> str:
    """A ring round a thing that the reader must look at."""
    return f"\\draw[{color},line width=1.4pt] {pt(x, y)} circle ({f(r)});\n"


def counter_row(n: int, x0: float, y: float, step: float, r: float = 0.25, kind: int = 1):
    """n counters in a row; gives back (code, places). The number of places is checked."""
    places = [(x0 + k * step, y) for k in range(n)]
    check_count("counters in the row", len(places), n)
    return "".join(counter(px, py, r, kind) for px, py in places), places


def cross(x: float, y: float, r: float, color: str = "accent") -> str:
    """Two strokes across a counter at (x, y): the counter is taken away."""
    d = r * 1.15
    return (f"\\draw[{color},line width=1.6pt,line cap=round] {pt(x - d, y - d)} -- {pt(x + d, y + d)};\n"
            f"\\draw[{color},line width=1.6pt,line cap=round] {pt(x - d, y + d)} -- {pt(x + d, y - d)};\n")


def frame_place(x: float, y: float, k: int, cell: float):
    """The centre of place k (0 to 9) of a ten frame with its lower left corner at (x, y); the same order as
    ten_frame: the top row first, left to right."""
    r, c = divmod(k, 5)
    return x + (c + 0.5) * cell, y + (1.5 - r) * cell


def take_away_frame(x: float, y: float, n: int, k: int, cell: float = 0.6) -> str:
    """A ten frame with n counters, of which the last k are crossed out. The crossed and the kept counters are
    counted and checked."""
    out = ten_frame(x, y, n, 0, cell)
    crossed = [frame_place(x, y, j, cell) for j in range(n - k, n)]
    check_count("crossed counters", len(crossed), k)
    check_count("counters kept", n - len(crossed), n - k)
    for cx, cy in crossed:
        out += cross(cx, cy, cell * 0.36)
    return out


def pin(x: float, y: float, s: float = 1.0, angle: float = 0, fill: str = "white") -> str:
    """A bowling pin that stands on (x, y), turned by angle degrees about its foot (90: lying to the left)."""
    w = 0.2 * s
    body = (f"{pt(-w * 0.55, 0)} .. controls {pt(-w * 1.25, w * 1.6)} and {pt(-w * 1.1, w * 2.6)} .. "
            f"{pt(-w * 0.45, w * 3.3)} .. controls {pt(-w * 0.35, w * 3.6)} and {pt(-w * 0.75, w * 4.1)} .. "
            f"{pt(0, w * 4.6)} .. controls {pt(w * 0.75, w * 4.1)} and {pt(w * 0.35, w * 3.6)} .. "
            f"{pt(w * 0.45, w * 3.3)} .. controls {pt(w * 1.1, w * 2.6)} and {pt(w * 1.25, w * 1.6)} .. "
            f"{pt(w * 0.55, 0)} -- cycle")
    return (f"\\begin{{scope}}[shift={{{pt(x, y)}}},rotate={f(angle)}]\n"
            f"\\fill[{fill},draw=ink,{LINE},line join=round] {body};\n"
            f"\\fill[accent!70] {pt(-w * 0.52, w * 3.0)} rectangle {pt(w * 0.52, w * 3.25)};\n"
            f"\\draw[ink,{LINE},line join=round] {body};\n"
            f"\\end{{scope}}\n")


# ---------------------------------------------------------------- added for Chapters 7 and 8

BUNDLE_W = 0.85  # the width of a bundle of ten sticks


def tens_and_ones(x: float, y: float, tens: int, ones: int, h: float = 1.6, gap: float = 0.22,
                  stick_step: float = 0.24, fill: str = "accent!45"):
    """`tens` bundles of ten sticks and then `ones` loose sticks, from x to the right, lower ends at y. Returns the
    TikZ code and the width. Every stick is counted, and the count must be 10 * tens + ones."""
    out, cx, n = "", x, 0
    for _ in range(tens):
        out += bundle(cx + BUNDLE_W / 2, y, h, fill)
        cx += BUNDLE_W + gap
        n += 10
    for _ in range(ones):
        out += stick(cx + 0.05, y, h, 0.09, fill)
        cx += stick_step
        n += 1
    check_count("sticks", n, 10 * tens + ones)
    width = cx - x - (gap if ones == 0 and tens else 0) - (stick_step - 0.1 if ones else 0)
    return out, width


def place_chart(x: float, y: float, tens: int, ones: int, colw: float = 3.4, h: float = 1.4, head: float = 0.6,
                digits: bool = True) -> str:
    """A chart with a tens column and an ones column, lower left corner at (x, y): the bundles stand in the tens
    column and the loose sticks in the ones column, and the digits are written under the columns."""
    top = y + h + 0.5 + head
    out = (f"\\fill[accent!10] {pt(x, top - head)} rectangle {pt(x + 2 * colw, top)};\n"
           f"\\draw[ink,{LINE}] {pt(x, y)} rectangle {pt(x + 2 * colw, top)};\n"
           f"\\draw[ink,{LINE}] {pt(x + colw, y)} -- {pt(x + colw, top)};\n"
           f"\\draw[ink,{THIN}] {pt(x, top - head)} -- {pt(x + 2 * colw, top - head)};\n")
    out += text(x + colw / 2, top - head / 2, "tens", "\\large", sans=True)
    out += text(x + 1.5 * colw, top - head / 2, "ones", "\\large", sans=True)
    if tens:
        wt = tens * BUNDLE_W + (tens - 1) * 0.12
        if wt > colw - 0.2:
            raise ValueError(f"{tens} bundles do not fit in a column {colw} wide")
        out += tens_and_ones(x + colw / 2 - wt / 2, y + 0.25, tens, 0, h, gap=0.12)[0]
    step = min(0.3, (colw - 0.4) / max(ones, 1))
    wo = (ones - 1) * step if ones else 0
    for k in range(ones):
        out += stick(x + 1.5 * colw - wo / 2 + k * step, y + 0.25, h, 0.09)
    if digits:
        out += text(x + colw / 2, y - 0.55, f"${tens}$", "\\Huge")
        out += text(x + 1.5 * colw, y - 0.55, f"${ones}$", "\\Huge")
    return out


def poly(points, fill: str = "accent!25", width: str = "1.2pt", color: str = "ink", closed: bool = True) -> str:
    """A flat shape with straight sides through the points, in order."""
    path = " -- ".join(pt(x, y) for x, y in points) + (" -- cycle" if closed else "")
    if fill and closed:
        return f"\\filldraw[fill={fill},draw={color},line width={width},line join=round] {path};\n"
    return f"\\draw[{color},line width={width},line join=round,line cap=round] {path};\n"


def corners(points, r: float = 0.09, color: str = "accent") -> str:
    """A dot on each corner of a flat shape."""
    return "".join(f"\\fill[{color},draw=ink,line width=0.4pt] {pt(x, y)} circle ({f(r)});\n" for x, y in points)


def regular(cx: float, cy: float, r: float, n: int, turn: float = 90):
    """The corners of a shape with n equal sides, centre (cx, cy), corners on a circle of radius r."""
    return [(cx + r * math.cos(math.radians(turn + 360 * k / n)), cy + r * math.sin(math.radians(turn + 360 * k / n)))
            for k in range(n)]


def lighter(fill: str, k: float = 0.5) -> str:
    """A lighter tint of a fill such as accent!25, for the top of a box or a cylinder."""
    name, _, p = fill.partition("!")
    return f"{name}!{int(round(float(p or 100) * k))}"


DEPTH = (0.42, 0.3)  # the way back in the pictures of solid shapes, per unit of depth


def solid_box(x: float, y: float, w: float, h: float, d: float, fill: str = "accent!25") -> str:
    """A box with its front face from (x, y) to (x + w, y + h); the depth d goes back along DEPTH."""
    dx, dy = DEPTH[0] * d, DEPTH[1] * d
    front = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    top = [(x, y + h), (x + w, y + h), (x + w + dx, y + h + dy), (x + dx, y + h + dy)]
    side = [(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h)]
    return poly(side, darker(fill, 60), "1pt") + poly(top, lighter(fill), "1pt") + poly(front, fill, "1pt")


def solid_cube(x: float, y: float, a: float, fill: str = "accent!25") -> str:
    return solid_box(x, y, a, a, a, fill)


def solid_cylinder(x: float, y: float, r: float, h: float, fill: str = "accent!25") -> str:
    """An upright cylinder: (x, y) is the centre of the bottom face; the faces are drawn as flat ellipses."""
    ry = r * 0.32
    return (f"\\filldraw[fill={fill},draw=ink,line width=1pt] {pt(x - r, y)} -- {pt(x - r, y + h)} "
            f"arc (180:360:{f(r)} and {f(ry)}) -- {pt(x + r, y)} arc (0:-180:{f(r)} and {f(ry)}) -- cycle;\n"
            f"\\filldraw[fill={lighter(fill)},draw=ink,line width=1pt] {pt(x, y + h)} ellipse ({f(r)} and {f(ry)});\n")


def solid_cone(x: float, y: float, r: float, h: float, fill: str = "accent!25") -> str:
    """An upright cone: (x, y) is the centre of the round face at the bottom."""
    ry = r * 0.32
    return (f"\\filldraw[fill={fill},draw=ink,line width=1pt,line join=round] {pt(x - r, y)} -- {pt(x, y + h)} -- "
            f"{pt(x + r, y)} arc (0:-180:{f(r)} and {f(ry)}) -- cycle;\n"
            f"\\draw[ink,line width=0.5pt,dash pattern=on 2pt off 1.5pt] {pt(x + r, y)} arc (0:180:{f(r)} and {f(ry)});\n")


def solid_sphere(x: float, y: float, r: float, fill: str = "accent!25") -> str:
    """A ball with its centre at (x, y), with a light patch and an equator line so that it looks round."""
    return (f"\\filldraw[fill={fill},draw=ink,line width=1pt] {pt(x, y)} circle ({f(r)});\n"
            f"\\fill[white,opacity=0.7,rotate around={{35:{pt(x - r * 0.38, y + r * 0.42)}}}] "
            f"{pt(x - r * 0.38, y + r * 0.42)} ellipse ({f(r * 0.22)} and {f(r * 0.13)});\n"
            f"\\draw[ink,line width=0.4pt] {pt(x - r, y)} arc (180:360:{f(r)} and {f(r * 0.3)});\n")


def clip(x: float, y: float, length: float = 1.0, h: float = 0.3, color: str = "accent") -> str:
    """A paper clip lying from x to x + length, centred on y: an outer loop and an inner loop of wire."""
    r = h / 2
    out = (f"\\draw[{color},line width=1.1pt,rounded corners={f(r * 28.45 * 0.95)}pt] {pt(x + length * 0.75, y - r)} -- "
           f"{pt(x, y - r)} -- {pt(x, y + r)} -- {pt(x + length, y + r)} -- {pt(x + length, y - r * 0.55)} -- "
           f"{pt(x + length * 0.22, y - r * 0.55)} -- {pt(x + length * 0.22, y + r * 0.5)} -- {pt(x + length * 0.82, y + r * 0.5)} "
           f"-- {pt(x + length * 0.82, y - r * 0.1)};\n")
    return out
