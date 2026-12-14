"""A1, Chapter 2, fig:roundoff.

Two systems whose right sides are known only to within 0.1. Each equation then gives a band
(grey) instead of a line, and the points that solve both equations to within 0.1 fill the region
where the bands cross (accent). (a) x + y = 2 and x - y = 0 cross at a wide angle: the region is a
small square around (1, 1). (b) x + y = 2 and x + 1.2y = 2.2 are nearly parallel: the region is a
long thin parallelogram from (-0.1, 2) to (2.1, 0), though the exact solution is again (1, 1).
The program clips each band to the window, finds the region as the intersection of the four
half-planes, and checks its corners against the formulas for the solution."""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import CONSTR, CURVE, VECTOR, clip_line, f, panel_label  # noqa: E402

EPS = 0.1
X0, X1, Y0, Y1 = -0.5, 2.5, -0.5, 2.5
CASES = [("a", "lines far from parallel", [(1, 1, 2), (1, -1, 0)]),
         ("b", "nearly parallel lines", [(1, 1, 2), (1, 1.2, 2.2)])]
LABELS = {(1, 1, 2): "x + y = 2", (1, -1, 0): "x - y = 0", (1, 1.2, 2.2): "x + 1.2y = 2.2"}


def clip(poly, a, b, c):
    """Sutherland-Hodgman: the part of the polygon where a x + b y <= c."""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        fp, fq = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if fp <= 0:
            out.append(p)
        if fp * fq < 0:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


BOX = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]


def band(a, b, c):
    return clip(clip(BOX, a, b, c + EPS), -a, -b, -(c - EPS))


def region(rows):
    poly = BOX
    for a, b, c in rows:
        poly = clip(clip(poly, a, b, c + EPS), -a, -b, -(c - EPS))
    return poly


def solve(rows, d1, d2):
    (a1, b1, c1), (a2, b2, c2) = [[Fraction(str(t)) for t in r] for r in rows]
    c1, c2 = c1 + Fraction(str(d1)), c2 + Fraction(str(d2))
    det = a1 * b2 - a2 * b1
    return (c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det


for _, _, rows in CASES:
    assert solve(rows, 0, 0) == (1, 1)
# the corners of the region in (b): the far ends come from right sides moved in opposite directions
assert solve(CASES[1][2], -EPS, EPS) == (Fraction(-1, 10), 2)
assert solve(CASES[1][2], EPS, -EPS) == (Fraction(21, 10), 0)


def panel(rows, dx, letter, words, scale=1.25):
    def P(p):
        return f"({f(dx + scale * p[0])},{f(scale * p[1])})"
    out = [f"\\draw[muted!25, {CONSTR}] {P((X0, Y0))} rectangle {P((X1, Y1))};"]
    for v in range(0, 3):
        out.append(f"\\draw[muted!25, {CONSTR}] {P((v, Y0))} -- {P((v, Y1))};")
        out.append(f"\\draw[muted!25, {CONSTR}] {P((X0, v))} -- {P((X1, v))};")
        out.append(f"\\node[muted, font=\\scriptsize, below] at {P((v, Y0))} {{${v}$}};")
        out.append(f"\\node[muted, font=\\scriptsize, left] at {P((X0, v))} {{${v}$}};")
    for a, b, c in rows:
        out.append(f"\\fill[muted!22] " + " -- ".join(P(p) for p in band(a, b, c)) + " -- cycle;")
    for k, (a, b, c) in enumerate(rows):
        p, q = clip_line(a, b, c, X0, X1, Y0, Y1)
        out.append(f"\\draw[{['ink', 'muted'][k]}, {VECTOR}] {P(p)} -- {P(q)};")
    reg = region(rows)
    out.append(f"\\filldraw[fill=accent!55, draw=accent, {VECTOR}] " + " -- ".join(P(p) for p in reg) + " -- cycle;")
    out.append(f"\\fill[ink] {P((1, 1))} circle (1.4pt);")
    # equation labels at the ends of the lines, outside the window
    for k, (a, b, c) in enumerate(rows):
        p, q = clip_line(a, b, c, X0, X1, Y0, Y1)
        if k == 0:
            end, anchor = min((p, q), key=lambda t: t[0]), "south"
        elif letter == "a":
            end, anchor = max((p, q), key=lambda t: t[0]), "south"
        else:
            end, anchor = max((p, q), key=lambda t: t[0]), "west"
        out.append(f"\\node[{['ink', 'muted'][k]}, font=\\small, anchor={anchor}] at {P(end)} {{${LABELS[(a, b, c)]}$}};")
    out.append(panel_label(dx + scale * (X0 + X1) / 2, scale * Y0 - 0.45, letter, words))
    return out


def tikz() -> str:
    out = []
    for k, (letter, words, rows) in enumerate(CASES):
        out += panel(rows, 6.6 * k, letter, words)
    return "\n".join(out)
