"""D7, Chapter 11, fig:glim-opening. Three sequences of graphs with 10, 30 and 90 vertices, and their limits.

The rows are a random graph, the folded half graph and the growing graph of the text. The program checks the edge
densities.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from glimkit import edge_density, folded, frame, growing, rect, sample, shade  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SIZES = (10, 30, 90)
ROWS = [[sample(lambda x, y: 0.5, n, 1)[0] for n in SIZES], [folded(n) for n in SIZES],
        [growing(n, 1) for n in SIZES]]
assert [edge_density(folded(n)) for n in SIZES] == [0.5, 0.5, 0.5]
assert all(abs(edge_density(row[2]) - 0.5) < 0.02 for row in ROWS)

ALT = ("Three rows of four squares. In the first row black and white cells without a pattern get finer and finer, and "
       "the last square is an even gray. In the second row a black staircase fills the lower right half and becomes a "
       "black triangle. In the third row the cells near the diagonal from the upper left to the lower right are "
       "mostly black, and the upper right and lower left corners are mostly white. The last square of this row shows "
       "the same with smooth shades of gray.")
SIDE, STEP = 10, 11.6


@figure("d7-glim-opening", size=(FULL, 3.6), alt=ALT)
def draw(c):
    for r, row in enumerate(ROWS):
        y = -r * STEP
        c.text((-0.4, y - SIDE / 2), f"({'abc'[r]})", pos="left")
        for s, g in enumerate(row):
            shade(c, g, s * STEP, y, SIDE)
    for s, n in enumerate(SIZES):
        c.label((s * STEP + SIDE / 2, 0), f"n = {n}", pos="above", size="footnotesize")
    x = 3 * STEP
    c.text((x + SIDE / 2, 0), "limit", pos="above", size="footnotesize")
    c.region(rect(x, x + SIDE, -SIDE, 0), color="ink", k=0.5)
    y = -STEP
    c.region([(x, y - SIDE), (x + SIDE, y - SIDE), (x + SIDE, y)], color="ink", k=0.0)
    y = -2 * STEP
    levels = 40
    for k in range(levels):         # the points with min(x, y) / max(x, y) >= t, from t = 0 to t near 1
        t = k / levels
        wedge = [(0, 0), (t, 1), (1, 1), (1, t)] if k else [(0, 0), (0, 1), (1, 1), (1, 0)]
        c.region([(x + SIDE * u, y - SIDE * v) for u, v in wedge], color="ink", k=1 - (k + 0.5) / levels)
    for r in range(3):
        frame(c, x, x + SIDE, -r * STEP - SIDE, -r * STEP)
