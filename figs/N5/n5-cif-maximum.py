"""N5, Chapter 4, fig:cif-maximum.

The level curves |z^2 - 1| = c of f(z) = z^2 - 1 on the square [-1.5, 1.5] x [-1.5, 1.5], for c = 0.5, 1, 1.5, 2 and
3. They are the ovals of Cassini with foci -1 and 1: in polar form r^4 - 2 r^2 cos 2t + 1 = c^2. For c < 1 each level
set has two loops, for c = 1 it is the lemniscate, and for c > 1 one oval. The largest value of |f| on the closed
square is |(1.5 + 1.5i)^2 - 1| = sqrt(21.25) = 4.61, at the four corners, on the boundary. The smallest is 0, at the
zeros -1 and 1 of f.

The method: the program solves the polar equation for r^2 on a fine grid of angles, checks |f| = c at each point it
draws, and finds the maximum of |f| on a grid of the square.
"""

import math

from mhb.figlib import FULL, figure

LEVELS = (0.5, 1, 1.5, 2, 3)
H = 1.5


def f(z):
    return z * z - 1


def loops(c):
    """The level set |z^2 - 1| = c as closed polylines."""
    out = []
    if c > 1:
        pts = []
        for k in range(721):
            t = 2 * math.pi * k / 720
            r2 = math.cos(2 * t) + math.sqrt(c * c - math.sin(2 * t) ** 2)
            pts.append((math.sqrt(r2) * math.cos(t), math.sqrt(r2) * math.sin(t)))
        out.append(pts)
        return out
    tmax = math.asin(min(c, 1.0)) / 2
    for base in (0.0, math.pi):
        plus, minus = [], []
        for k in range(401):
            t = -tmax + 2 * tmax * k / 400
            d = max(c * c - math.sin(2 * t) ** 2, 0.0)
            for sign, lst in ((1, plus), (-1, minus)):
                r2 = max(math.cos(2 * t) + sign * math.sqrt(d), 0.0)
                s = base + t
                lst.append((math.sqrt(r2) * math.cos(s), math.sqrt(r2) * math.sin(s)))
        out.append(plus + minus[::-1])
    return out


def clip(pts):
    """Split a polyline into the pieces inside the square."""
    pieces, cur = [], []
    for p in pts:
        if abs(p[0]) <= H and abs(p[1]) <= H:
            cur.append(p)
        elif cur:
            pieces.append(cur)
            cur = []
    if cur:
        pieces.append(cur)
    return [q for q in pieces if len(q) > 1]


for c in LEVELS:
    for loop in loops(c):
        assert all(abs(abs(f(complex(*p))) - c) < 1e-6 for p in loop)
GRID = [complex(-H + 2 * H * i / 60, -H + 2 * H * j / 60) for i in range(61) for j in range(61)]
TOP = max(abs(f(z)) for z in GRID)
assert abs(TOP - math.sqrt(21.25)) < 1e-12
assert all(abs(z.real) == H and abs(z.imag) == H for z in GRID if abs(abs(f(z)) - TOP) < 1e-12)
ALT = ("A square with level curves of the modulus of z squared minus 1. Small ovals surround the points minus 1 and "
       "1, a figure eight passes through 0, and larger ovals surround both points and leave the square near its "
       "sides. Dots at the four corners mark where the modulus is largest.")


@figure("n5-cif-maximum", size=(FULL * 0.45, 2.4), alt=ALT)
def maximum(c):
    c.view(-1.75, 1.8, -1.7, 1.75)
    c.polygon([(-H, -H), (H, -H), (H, H), (-H, H)], color="ink", width=0.6)
    for k, lev in enumerate(LEVELS):
        for loop in loops(lev):
            for piece in clip(loop):
                c.curve(piece, color=f"series{k + 1}", width=0.8)
    for p in ((-1, 0), (1, 0)):
        c.point(p, color="ink", r=1.4)
    c.label((1, 0), "1", pos="below", size="scriptsize")
    c.label((-1, 0), "-1", pos="below", size="scriptsize")
    for sx in (-1, 1):
        for sy in (-1, 1):
            c.point((sx * H, sy * H), color="ink", r=2.2)
    for x, y, s in ((0, 0, "1"), (0, math.sqrt(0.5), "1.5"), (0, 1, "2"), (0, math.sqrt(2), "3"), (1, 0.27, "0.5")):
        # The label 3 sits just under the top side of the square, so it gets a halo.
        c.label((x, y), s, pos="above", size="scriptsize", gap=1.2, halo=s == "3")
    c.label((H, H), "|f| = 4.61", pos="above left", size="scriptsize")
