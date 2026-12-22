"""P4, Chapter 5, fig:ppp-plane. A simulated Poisson process of rate 50 on the unit square, numpy seed 5.

Panel (a) draws the points. Panel (b) writes the count of each of the 25 cells of a grid and shades the cell by it.
The number of points is drawn from the Poisson law of mean 50, and the points are uniform. The program checks that
the counts add up to the number of points and that the largest count is below 8.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(5)
P = rng.random((rng.poisson(50), 2))
CELL = np.zeros((5, 5), dtype=int)
for x, y in P:
    CELL[int(5 * x), int(5 * y)] += 1
assert CELL.sum() == len(P) and CELL.max() < 8

ALT = (f"Two squares. (a) {len(P)} points scattered at random in the unit square, with clusters and empty parts. "
       f"(b) The same square cut into 25 cells, with the number of points in each cell, from {CELL.min()} to "
       f"{CELL.max()}.")


@figure("p4-ppp-plane", size=(FULL, 2.3), panels=2, alt=ALT)
def plane(a, b):
    for p in (a, b):
        p.view(-0.03, 1.03, -0.03, 1.03)
    for x, y in P:
        a.point((float(x), float(y)), color="accent", r=1.2)
    for i in range(5):
        for j in range(5):
            n, x, y = int(CELL[i, j]), i / 5, j / 5
            if n:
                b.region([(x, y), (x + 0.2, y), (x + 0.2, y + 0.2), (x, y + 0.2)], color="accent", k=1 - 0.08 * n)
            b.label((x + 0.1, y + 0.1), str(n), pos="center", size="footnotesize")
    for k in range(1, 5):
        for p in (a, b):
            p.segment((k / 5, 0), (k / 5, 1), color="light", width=0.4)
            p.segment((0, k / 5), (1, k / 5), color="light", width=0.4)
    for p in (a, b):
        p.curve([(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)], color="ink", width=0.6)
