"""A2, Chapter 6, fig:jor-opening. The five nilpotent 4 x 4 Jordan matrices and their dot diagrams.

One group for each partition of 4, largest parts first: 4, 3+1, 2+2, 2+1+1, 1+1+1+1. The lower part of a group is
the 4 x 4 matrix N_{k_1} + ... + N_{k_s}, drawn as a grid with a shaded square for each block and the entry 1 in
each place (i, i + 1) inside a block. The upper part is the dot diagram: one column of dots for each block, as tall
as the block. The method: the program builds the matrix from the parts and checks that its rank is 4 minus the
number of blocks, the number of dots in the top row.
"""

import numpy as np

from mhb.figlib import FULL, figure

PARTS = [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
CELL = 0.32
GAP = 2.05


def matrix(parts):
    n = sum(parts)
    m = np.zeros((n, n), dtype=int)
    at = 0
    for k in parts:
        for i in range(k - 1):
            m[at + i, at + i + 1] = 1
        at += k
    return m


for p in PARTS:
    assert np.linalg.matrix_rank(matrix(p)) == 4 - len(p)

ALT = ("Five groups side by side. Each group has a small diagram of dots above a 4 by 4 grid. The grids show the "
       "nilpotent Jordan matrices for the partitions 4, 3 plus 1, 2 plus 2, 2 plus 1 plus 1 and 1 plus 1 plus 1 "
       "plus 1: shaded squares on the diagonal for the blocks, with ones directly above the diagonal inside each "
       "block. The dot diagrams have one column of dots for each block, as tall as the block.")


@figure("a2-jor-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    for g, parts in enumerate(PARTS):
        x0 = g * GAP
        m = matrix(parts)
        # the matrix: blocks, grid, entries
        at = 0
        for k in parts:
            a, b = x0 + at * CELL, x0 + (at + k) * CELL
            c.region([(a, -at * CELL), (b, -at * CELL), (b, -(at + k) * CELL), (a, -(at + k) * CELL)],
                     color="accent", edge="accent")
            at += k
        c.polygon([(x0, 0), (x0 + 4 * CELL, 0), (x0 + 4 * CELL, -4 * CELL), (x0, -4 * CELL)], color="muted",
                  width=0.4)
        for i in range(4):
            for j in range(4):
                ctr = (x0 + (j + 0.5) * CELL, -(i + 0.5) * CELL)
                if m[i, j]:
                    c.label(ctr, "1", pos="center", size="footnotesize")
                else:
                    c.label(ctr, "0", pos="center", size="scriptsize", color="muted")
        # the dot diagram, centred above the matrix
        w = (len(parts) - 1) * 0.22
        for col, k in enumerate(parts):
            for row in range(k):
                c.point((x0 + 2 * CELL - w / 2 + col * 0.22, 1.25 - row * 0.22), r=1.9)
        c.label((x0 + 2 * CELL, -4 * CELL), "+".join(map(str, parts)), pos="below", gap=4)
