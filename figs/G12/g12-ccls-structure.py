"""G12, Chapter 10, fig:ccls-structure.

The cocharacters of R x SU(2), U(1) x SU(2) and U(2) in the plane of the diagonal matrices diag(x, y).

The program tests which points give the neutral element: for (z, k) = (e^{2 pi i c}, d) with c = (x + y)/2 and
d = diag(e^{2 pi i a}, e^{-2 pi i a}), a = (x - y)/2. It checks the index 2.
"""

import cmath
import math

import numpy as np

from _ccls import draw, points
from mhb.figlib import FULL, figure

BOX = (2.1, 2.1)
ROOT = [(1, -1)]
DATA = [(ROOT, r"$\mathbb{R} \times SU(2)$"), ([(1, 1), (1, -1)], r"$U(1) \times SU(2)$"), ([(1, 0), (0, 1)], "$U(2)$")]


def one(t):
    return abs(cmath.exp(2j * math.pi * t) - 1) < 1e-9


G = [(x, y) for x in np.arange(-4, 5) / 2 for y in np.arange(-4, 5) / 2]
TESTS = [lambda x, y: abs(x + y) < 1e-9 and one((x - y) / 2), lambda x, y: one((x + y) / 2) and one((x - y) / 2),
         lambda x, y: one(x) and one(y)]
for (basis, _), test in zip(DATA, TESTS):
    assert sorted(p for p in G if test(*p)) == points(basis, BOX)
assert abs(np.linalg.det([(1, 1), (1, -1)])) == 2
ALT = ("Three sets of points with two opposite arrows. In the first the points lie on one line, in the second they form a "
       "coarse grid in diagonal position, in the third a square grid with twice as many points.")


@figure("g12-ccls-structure", size=(FULL, 2.2), panels=3, alt=ALT)
def picture(x, y, z):
    for c, (basis, name) in zip((x, y, z), DATA):
        c.path([(-2.3, -2.3), (2.3, 2.3)], color="light", width=0.6)
        c.path([(-2.3, 2.3), (2.3, -2.3)], color="light", width=0.6)
        draw(c, basis, [(1, -1), (-1, 1)], BOX, ROOT)
        c.caption = name
    x.label((2.3, 2.3), r"i\mathfrak{z}", pos="below right", gap=2, size="footnotesize")
    x.label((1, -1), r"\alpha^\vee", pos="above right", gap=3, size="footnotesize", color="accent")
