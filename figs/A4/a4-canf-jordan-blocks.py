"""A4, Chapter 10, fig:canf-jordan-blocks. N = J_3(0) + J_1(0) + J_1(0) + J_1(0) and the diagram of its blocks.

The ranks of N^0, N^1, N^2, N^3 are 6, 2, 1, 0. The drop r_{k-1} - r_k is the number of blocks of size at least k,
which is the length of column k of the diagram with rows 3, 1, 1, 1. The method: the program builds N, computes the
ranks, checks them, and checks that the drops 4, 1, 1 are the column lengths of the diagram.
"""

import numpy as np

from mhb.figlib import FULL, figure

SIZES = [3, 1, 1, 1]
n = sum(SIZES)
N = np.zeros((n, n), dtype=int)
at = 0
for k in SIZES:
    for i in range(k - 1):
        N[at + i, at + i + 1] = 1
    at += k
R = [np.linalg.matrix_rank(np.linalg.matrix_power(N, k)) for k in range(4)]
assert R == [6, 2, 1, 0]
DROPS = [R[k - 1] - R[k] for k in range(1, 4)]
COLS = [sum(1 for e in SIZES if e >= k) for k in range(1, max(SIZES) + 1)]
assert DROPS == COLS == [4, 1, 1]

ALT = ("Two panels. Left: a 6 by 6 grid of zeros and ones with a shaded 3 by 3 block in the top left corner, with ones "
       "above its diagonal, and three shaded 1 by 1 blocks below it on the diagonal. Right: four left-aligned rows of "
       "boxes with 3, 1, 1 and 1 boxes. Under the three columns are their lengths 4, 1 and 1, "
       "marked as the drops r sub k minus 1 minus r sub k of the ranks.")

S = 0.34


@figure("a4-canf-jordan-blocks", size=(FULL, 2.3), panels=2, ratios=[1.2, 1], share=False, alt=ALT)
def jordan_blocks(c1, c2):
    at = 0
    for k in SIZES:
        a, b = at * S, (at + k) * S
        c1.region([(a, -a), (b, -a), (b, -b), (a, -b)], color="accent", edge="accent")
        at += k
    c1.polygon([(0, 0), (n * S, 0), (n * S, -n * S), (0, -n * S)], color="muted", width=0.4)
    for i in range(n):
        for j in range(n):
            v = N[i, j]
            c1.label(((j + 0.5) * S, -(i + 0.5) * S), str(v), pos="center",
                     size="scriptsize" if v == 0 else "footnotesize", color="muted" if v == 0 else "ink", gap=0)
    c1.caption = r"$N$"
    for i, e in enumerate(SIZES):
        y = -(i + 1) * S
        c2.label((-0.1, y + S / 2), f"J_{e}(0)", pos="left", size="footnotesize")
        for j in range(e):
            x = j * S
            c2.region([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="accent")
            c2.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="ink", width=0.5)
    for k, d in enumerate(DROPS):
        c2.label((k * S + S / 2, -len(SIZES) * S - 0.06), str(d), pos="below", size="footnotesize", color="accent")
    c2.label((-0.1, -len(SIZES) * S - 0.06 - 0.1), "r_{k-1} - r_k", pos="left", size="footnotesize", color="accent")
    c2.caption = r"$\text{block sizes } 3, 1, 1, 1$"
