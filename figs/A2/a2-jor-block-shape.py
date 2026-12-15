"""A2, Chapter 6, fig:jor-block-shape. The Jordan matrix J_3(2) + J_1(2) + J_2(-1) + J_1(-1).

A 7 x 7 grid with a shaded square for each block. The diagonal holds the eigenvalues, the places (i, i + 1) inside
a block hold 1, and all the other entries are 0. The method: the program builds the matrix from the list of blocks
and writes its entries in the cells.
"""

import numpy as np

from mhb.figlib import WIDE, figure

BLOCKS = [(2, 3), (2, 1), (-1, 2), (-1, 1)]
n = sum(k for _, k in BLOCKS)
J = np.zeros((n, n), dtype=int)
at = 0
for lam, k in BLOCKS:
    for i in range(k):
        J[at + i, at + i] = lam
        if i + 1 < k:
            J[at + i, at + i + 1] = 1
    at += k
assert n == 7 and np.trace(J) == 3 * 2 + 2 + 2 * -1 - 1
assert np.linalg.matrix_rank(J - 2 * np.eye(n)) == 5          # two blocks for 2
assert np.linalg.matrix_rank(J + np.eye(n)) == 5              # two blocks for -1

ALT = ("A 7 by 7 grid of numbers. Four shaded squares lie along the diagonal, of sizes 3, 1, 2 and 1. The diagonal "
       "reads 2, 2, 2, 2, minus 1, minus 1, minus 1. Inside the first block and the third block, the entries directly "
       "above the diagonal are 1. All the other entries are 0.")


@figure("a2-jor-block-shape", size=(WIDE, 2.6), alt=ALT)
def block_shape(c):
    s = 0.42
    at = 0
    for _, k in BLOCKS:
        a, b = at * s, (at + k) * s
        c.region([(a, -a), (b, -a), (b, -b), (a, -b)], color="accent", edge="accent")
        at += k
    c.polygon([(0, 0), (n * s, 0), (n * s, -n * s), (0, -n * s)], color="muted", width=0.4)
    for i in range(n):
        for j in range(n):
            v = J[i, j]
            ctr = ((j + 0.5) * s, -(i + 0.5) * s)
            if v == 0:
                c.label(ctr, "0", pos="center", size="scriptsize", color="muted")
            else:
                c.label(ctr, str(v), pos="center", size="footnotesize")
    at = 0
    for lam, k in BLOCKS:                                   # the name of each block, at the right of its rows
        c.label((n * s, -(at + k / 2) * s), rf"J_{k}({lam})", pos="right", color="accent", size="footnotesize",
                gap=6)
        at += k
