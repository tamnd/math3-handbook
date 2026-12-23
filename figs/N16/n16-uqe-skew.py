"""N16, Chapter 5, fig:uqe-skew. Orbits of (0, 0) under F(x, y) = (x + alpha, y + 2x + alpha) for two values of alpha.

The program asserts the formula F^n(0, 0) = (n alpha, n^2 alpha) modulo 1. For alpha = sqrt 2 it asserts that each of
the 10 x 10 boxes has at least 8 of the 1500 points, and for alpha = 7/20 that the orbit has 20 points.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

N, M = 1500, 1 << 64
A = math.isqrt(2 * M * M) % M
x = y = 0
LEFT = []
for n in range(N):
    assert (x, y) == (n * A % M, n * n * A % M)
    LEFT.append((x / M, y / M))
    x, y = (x + A) % M, (y + 2 * x + A) % M
BOX = {}
for x, y in LEFT:
    k = (int(10 * x), int(10 * y))
    BOX[k] = BOX.get(k, 0) + 1
assert len(BOX) == 100 and min(BOX.values()) >= 8, sorted(BOX.values())[:3]

R = Fraction(7, 20)
x = y = Fraction(0)
RIGHT = set()
for n in range(N):
    RIGHT.add((x, y))
    x, y = (x + R) % 1, (y + 2 * x + R) % 1
assert RIGHT == {(n * R % 1, n * n * R % 1) for n in range(20)} and len(RIGHT) == 20

ALT = ("Two unit squares. The left one is covered evenly by 1500 small points. The right one has 20 larger points in a "
       "regular pattern.")


@figure("n16-uqe-skew", size=(FULL * 0.95, 2.5), panels=2, share=True, alt=ALT)
def skew(left, right):
    for c, name in ((left, r"\alpha = \sqrt2"), (right, r"\alpha = \tfrac{7}{20}")):
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
        for t in (0, 1):
            c.label((t, 0), str(t), pos="below", size="scriptsize")
        c.label((0, 1), "1", pos="left", size="scriptsize")
        c.label((0.5, 0), name, pos="below", gap=4, size="footnotesize")
    for p in LEFT:
        left.point(p, color="accent", r=0.5)
    for u, v in sorted(RIGHT):
        right.point((float(u), float(v)), color="accent", r=1.8)
