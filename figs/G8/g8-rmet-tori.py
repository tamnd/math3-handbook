"""G8, Chapter 1, fig:rmet-tori.

The square lattice and the hexagonal lattice, both with a cell of area 1. Each panel has a cell, the shortest nonzero
vectors (4 of the length 1 on the left, 6 of the length sqrt(2/sqrt 3) = 1.07457 on the right) and the circle through
their ends. The program finds the shortest vectors by a search over |m|, |n| <= 6.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

L = math.sqrt(2 / math.sqrt(3))
LATTICES = [(np.array([1.0, 0.0]), np.array([0.0, 1.0]), 1.0, 4),
            (np.array([L, 0.0]), np.array([L / 2, L * math.sqrt(3) / 2]), L, 6)]
assert abs(L - 1.07457) < 5e-6
SHORT = []
for a, b, want, count in LATTICES:
    assert abs(a[0] * b[1] - a[1] * b[0] - 1) < 1e-12
    vs = [m * a + n * b for m in range(-6, 7) for n in range(-6, 7) if (m, n) != (0, 0)]
    least = min(math.hypot(*v) for v in vs)
    short = [v for v in vs if math.hypot(*v) < least + 1e-9]
    assert abs(least - want) < 1e-12 and len(short) == count
    SHORT.append(short)
ALT = ("Two panels with lattice points. On the left, a square lattice with four arrows from the centre to the nearest "
       "points and a shaded square. On the right, a lattice of equilateral triangles with six arrows to the nearest "
       "points and a shaded parallelogram. A dashed circle passes through the ends of the arrows.")


@figure("g8-rmet-tori", size=(FULL, 2.1), panels=2, share=True, alt=ALT)
def tori(left, right):
    for c, (a, b, r, _), short in zip((left, right), LATTICES, SHORT):
        c.region([(0, 0), a, a + b, b], color="series1", k=0.8)
        c.circle((0, 0), r, color="muted", width=0.5, dash="dashed")
        for m in range(-4, 5):
            for n in range(-4, 5):
                p = m * a + n * b
                if abs(p[0]) < 2.4 and abs(p[1]) < 1.95:
                    c.point(p, r=1.2)
        for v in short:
            c.arrow((0, 0), v, color="series2", width=0.9)
        c.view(-2.4, 2.4, -1.95, 1.95)
