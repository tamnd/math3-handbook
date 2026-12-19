"""T4, Chapter 1, fig:cubc-shapes. The real points of the four running curves.

The curves are y^2 = x^3 - 2, y^2 = x^3 + 1, y^2 = x^3 - x and y^2 + y = x^3 - x, the last drawn as
(y + 1/2)^2 = x^3 - x + 1/4. The program checks the discriminants -4a^3 - 27b^2 = -108, -27, 4, 37/16, finds the real
roots of each cubic by bisection and checks that their number is 1 when the discriminant is negative and 3 when it is
positive.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure

CURVES = [(F(0), F(-2), 0.0), (F(0), F(1), 0.0), (F(-1), F(0), 0.0), (F(-1), F(1, 4), -0.5)]
DISC = [-4 * a ** 3 - 27 * b ** 2 for a, b, _ in CURVES]
assert DISC == [-108, -27, 4, F(37, 16)]


def roots(a, b):
    f = lambda x: x ** 3 + a * x + b
    grid = [-3 + i / 1000 for i in range(6001)]
    out = []
    for u, v in zip(grid, grid[1:]):
        if f(u) == 0:
            out.append(u)
        elif f(u) * f(v) < 0:
            lo, hi = u, v
            for _ in range(60):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            out.append((lo + hi) / 2)
    return out


ROOTS = [roots(float(a), float(b)) for a, b, _ in CURVES]
assert [len(r) for r in ROOTS] == [1, 1, 3, 3]
assert all((len(r) == 3) == (d > 0) for r, d in zip(ROOTS, DISC))

ALT = ("Four panels with the real points of the four running curves. First, y^2 = x^3 - 2, and second, "
       "y^2 = x^3 + 1: each is one unbounded piece opening to the right. Third, y^2 = x^3 - x: a closed oval over "
       "x from -1 to 0 and an unbounded piece from x = 1. Fourth, y^2 + y = x^3 - x: an oval and an unbounded piece, "
       "symmetric about the dashed line y = -1/2.")

TITLES = [r"y^2 = x^3 - 2", r"y^2 = x^3 + 1", r"y^2 = x^3 - x", r"y^2 + y = x^3 - x"]
XMAX = 2.3


@figure("t4-cubc-shapes", size=(FULL, 1.9), panels=4, aspect="auto", alt=ALT)
def plot(*cs):
    for c, (a, b, y0), rs, title in zip(cs, CURVES, ROOTS, TITLES):
        a, b = float(a), float(b)
        f = lambda x: max(x ** 3 + a * x + b, 0.0)
        c.axes(-1.6, 2.5, -3.6, 3.6, xlabel="x", ylabel="y", xticks=[], yticks=[], zero="", over=0.15)
        if y0:
            c.segment((-1.6, y0), (2.5, y0), color="muted", width=0.5, dash="dashed")
        lo = rs[-1]
        xs = [lo + (XMAX - lo) * (i / 300) ** 2 for i in range(301)]
        up = [(x, y0 + math.sqrt(f(x))) for x in xs]
        c.curve([(x, 2 * y0 - y) for x, y in reversed(up)] + up, color="accent")
        if len(rs) == 3:
            p, q = rs[0], rs[1]
            xs = [p + (q - p) * (1 - math.cos(math.pi * i / 200)) / 2 for i in range(201)]
            top = [(x, y0 + math.sqrt(f(x))) for x in xs]
            c.curve(top + [(x, 2 * y0 - y) for x, y in reversed(top)], color="accent", closed=True)
        c.label((0.45, -4.4), title, pos="center", size="scriptsize")
        c.view(-1.6, 2.6, -4.8, 3.8)
