"""G12, Chapter 7, fig:pewe-projective.

The dimensions 1, 8, 27, 64 of the irreducible parts of L^2(CP^2) as cubes of small cubes.

The program checks that binom(k+2, 2)^2 - binom(k+1, 2)^2 = (k+1)^3, and that these are the numbers that Weyl's product
(p + 1)(q + 1)(p + q + 2)/2 gives for p = q = k.
"""

import math

from mhb.figlib import FULL, figure

for k in range(40):
    d = math.comb(k + 2, 2) ** 2 - math.comb(k + 1, 2) ** 2
    assert d == (k + 1) ** 3 == (k + 1) * (k + 1) * (2 * k + 2) // 2
ALT = "Four cubes in a row, made of 1, 8, 27 and 64 small cubes."
S, OX, OY = 0.42, 0.17, 0.13


def cube(c, x, n):
    """Front, top and right face of an n x n x n cube in an oblique view, with the lines of the small cubes."""
    def P(u, v, w):
        return (x + S * u + OX * w, S * v + OY * w)
    front = [P(0, 0, 0), P(n, 0, 0), P(n, n, 0), P(0, n, 0)]
    top = [P(0, n, 0), P(n, n, 0), P(n, n, n), P(0, n, n)]
    side = [P(n, 0, 0), P(n, n, 0), P(n, n, n), P(n, 0, n)]
    for face, k in ((front, 0.9), (top, 0.8), (side, 0.66)):
        c.region(face, k=k)
    for i in range(n + 1):
        w = 1.0 if i in (0, n) else 0.45
        col = "ink" if i in (0, n) else "muted"
        lines = [(P(i, 0, 0), P(i, n, 0)), (P(0, i, 0), P(n, i, 0)), (P(i, n, 0), P(i, n, n)), (P(n, i, 0), P(n, i, n)),
                 (P(0, n, i), P(n, n, i)), (P(n, 0, i), P(n, n, i))]
        for p, q in lines:
            c.path([p, q], color=col, width=w)


@figure("g12-pewe-projective", size=(0.85 * FULL, 1.9), alt=ALT)
def picture(c):
    x = 0.0
    for k in range(4):
        n = k + 1
        cube(c, x, n)
        c.label((x + S * n / 2, 0), str(n ** 3), pos="below", gap=4)
        x += (S + OX) * n + 0.55
    c.label((x + 0.15, 0.4), r"\cdots", pos="center")
