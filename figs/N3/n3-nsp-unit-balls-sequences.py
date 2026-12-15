"""N3, Chapter 7, fig:nsp-unit-balls-sequences.

The sections of the closed unit balls of l^1, l^2 and l^infty by the plane of the sequences (x_1, x_2, 0, 0, ...):
the diamond |x_1| + |x_2| <= 1, the disc x_1^2 + x_2^2 <= 1 and the square max(|x_1|, |x_2|) <= 1. They are nested,
as ||x||_infty <= ||x||_2 <= ||x||_1.

The method: the program checks the inequalities between the three norms at random points.
"""

import math
import random

from mhb.figlib import FULL, figure

rng = random.Random(7)
for _ in range(1000):
    x = [rng.uniform(-1, 1) for _ in range(2)]
    n1, n2, ni = abs(x[0]) + abs(x[1]), math.hypot(*x), max(map(abs, x))
    assert ni <= n2 + 1e-15 <= n1 + 2e-15
ALT = ("Axes x_1 and x_2. A square with corners at plus and minus 1, a disc of radius 1 inside it that touches its "
       "sides, and a diamond inside the disc with corners at the points where the disc meets the axes.")


@figure("n3-nsp-unit-balls-sequences", size=(FULL * 0.45, 2.1), alt=ALT)
def balls(c):
    c.view(-1.45, 1.65, -1.35, 1.45)
    c.region([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="series3")
    c.region([(math.cos(2 * math.pi * k / 120), math.sin(2 * math.pi * k / 120)) for k in range(120)],
             color="series2")
    c.region([(1, 0), (0, 1), (-1, 0), (0, -1)], color="series1")
    c.axes(-1.25, 1.25, -1.2, 1.2, xlabel="x_1", ylabel="x_2", xticks=(), yticks=(), zero="", over=0.1)
    c.label((1, 0), "1", pos="below right", size="scriptsize")
    c.label((0, 1), "1", pos="above left", size="scriptsize")
    c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="series3", width=1.0)
    c.circle((0, 0), 1, color="series2", width=1.0)
    c.polygon([(1, 0), (0, 1), (-1, 0), (0, -1)], color="series1", width=1.0)
    c.label((0.32, 0.32), r"\ell^1", pos="center", size="scriptsize", color="series1")
    c.label((0.6, 0.6), r"\ell^2", pos="center", size="scriptsize", color="series2")
    c.label((0.88, 0.88), r"\ell^\infty", pos="center", size="scriptsize", color="series3")
