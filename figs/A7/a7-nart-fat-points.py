"""A7, Chapter 3, fig:nart-fat-points. The fat points k[x, y]/(x, y)^2 and k[x, y]/(x^2, y) at the origin.

Each panel shows the origin with arrows for the tangent directions of the fat point, the directions in the dual of
m/m^2, and lists the monomials outside the ideal, a basis of the ring. Left: (x, y)^2, length 3, every direction.
Right: (x^2, y), length 2, only the x direction. The program counts the monomials, and finds dim m/m^2 as the number
of degree-1 monomials outside the ideal.
"""

import math

from mhb.figlib import WIDE, figure, tint

IDEALS = [("(x, y)^2", [(2, 0), (1, 1), (0, 2)]), ("(x^2, y)", [(2, 0), (0, 1)])]


def outside(gens, n=4):
    return [(a, b) for a in range(n) for b in range(n) if not any(a >= g and b >= h for g, h in gens)]


LEN = [len(outside(g)) for _, g in IDEALS]
TAN = [len([m for m in outside(g) if sum(m) == 1]) for _, g in IDEALS]
assert LEN == [3, 2] and TAN == [2, 1]
NAMES = {(0, 0): "1", (1, 0): "x", (0, 1): "y"}
assert [[NAMES[m] for m in sorted(outside(g))] for _, g in IDEALS] == [["1", "y", "x"], ["1", "x"]]

ALT = ("Two panels. Left, labeled k[x, y]/(x, y)^2 with basis 1, x, y: a dot at the origin with eight short arrows "
       "pointing out in all directions. Right, labeled k[x, y]/(x^2, y) with basis 1, x: a dot at the origin with two "
       "short arrows along the horizontal axis only.")

COL = "accent"
R = 0.6


@figure("a7-nart-fat-points", size=(WIDE, 1.9), panels=2, alt=ALT)
def fat_points(left, right):
    for c in (left, right):
        c.segment((-1.0, 0), (1.0, 0), color="muted", width=0.4)
        c.segment((0, -0.8), (0, 0.8), color="muted", width=0.4)
    for j in range(8):
        t = math.pi * j / 4
        left.arrow((0, 0), (R * math.cos(t), R * math.sin(t)), color=tint(COL, 0.3), width=0.6)
    for s in (-1, 1):
        right.arrow((0, 0), (s * R, 0), color=tint(COL, 0.3), width=0.6)
    for c, (name, _), basis, n in zip((left, right), IDEALS, ("1, x, y", "1, x"), LEN):
        c.point((0, 0), color=COL, r=2.0)
        c.label((0, -0.85), f"k[x, y]/{name}", pos="below", size="footnotesize")
        c.label((0, 0.85), f"\\text{{basis }} {basis},\\ \\ell = {n}", pos="above", size="scriptsize", color="muted")
