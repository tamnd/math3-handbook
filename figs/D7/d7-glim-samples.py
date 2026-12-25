"""D7, Chapter 11, fig:glim-samples. Samples from the graphon xy with 20, 80 and 320 points.

Each sample starts the random numbers of examples/D7/limits with the seed 1. The program checks the edge densities of
the three graphs, which are near 1/4 for the larger ones.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from glimkit import edge_density, frame, sample, shade  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SIZES = (20, 80, 320)
PICTURES = []
for n in SIZES:
    g, x = sample(lambda s, t: s * t, n, 1)
    order = sorted(range(n), key=lambda i: x[i])
    PICTURES.append([[g[i][j] for j in order] for i in order])
assert all(abs(edge_density(g) - d) < 1e-4 for g, d in zip(PICTURES, (0.3550, 0.2834, 0.2357), strict=True))
BIG = PICTURES[2]
PICTURES[2] = [[sum(BIG[8 * i + s][8 * j + t] for s in range(8) for t in range(8)) / 64 for j in range(40)]
               for i in range(40)]

ALT = ("Four squares. The first has 20 rows of black and white cells, the second 80 rows, and the third 40 rows of "
       "gray cells. The last has smooth shades of gray, white along the upper and the left side and black in the lower "
       "right corner. The samples have few black cells near the upper left corner and many near the lower right one.")
SIDE, STEP = 10, 11.2


@figure("d7-glim-samples", size=(FULL, 1.5), alt=ALT)
def draw(c):
    for s, m in enumerate(PICTURES):
        shade(c, m, s * STEP, SIDE, SIDE)
        c.label((s * STEP + SIDE / 2, 0), f"n = {SIZES[s]}", pos="below", size="footnotesize")
    x, levels = 3 * STEP, 40
    for k in range(1, levels):      # the points with u v >= t: the curve v = t / u and the corner
        t = k / levels
        us = [t ** (1 - i / 24) for i in range(25)]
        c.region([(x + SIDE * u, SIDE - SIDE * t / u) for u in us] + [(x + SIDE, 0)], color="ink",
                 k=1 - (k + 0.5) / levels)
    frame(c, x, x + SIDE, 0, SIDE)
    c.label((x + SIDE / 2, 0), "W", pos="below", size="footnotesize")
