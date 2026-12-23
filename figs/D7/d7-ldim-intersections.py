"""D7, Chapter 8, fig:ldim-intersections. The inclusion matrix N_2 for all triples in [5], and two products.

The method: all matrices are computed with exact integers. The program checks that the entry of the product for A and B is
binom(|A cap B|, 2), and that the combination of the three products is twice the identity matrix.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from itertools import combinations  # noqa: E402
from math import comb  # noqa: E402

from ldimkit import cells, gram, numbers  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TRIPLES = list(combinations(range(1, 6), 3))


def inclusion(i):
    return [[int(set(s) <= set(t)) for t in TRIPLES] for s in combinations(range(1, 6), i)]


def columns(m):
    return [list(r) for r in zip(*m, strict=True)]


N = [inclusion(i) for i in range(3)]
P = [gram(columns(m)) for m in N]
TEN = range(10)
assert all(P[i][a][b] == comb(len(set(TRIPLES[a]) & set(TRIPLES[b])), i) for i in range(3) for a in TEN for b in TEN)
M = [[2 * P[2][a][b] - 2 * P[1][a][b] + 2 * P[0][a][b] for b in TEN] for a in TEN]
assert M == [[2 * int(a == b) for b in TEN] for a in TEN]
ALT = ("Three tables with ten rows and ten columns. Left: filled and empty cells, three filled cells in each row and in each "
       "column. Middle: numbers, 3 on the diagonal and 0 or 1 at the other places. Right: 2 on the diagonal and 0 at "
       "all other places.")


@figure("d7-ldim-intersections", size=(FULL, 1.95), panels=3, aspect="equal", alt=ALT)
def intersections(a, b, c):
    cells(a, N[2], at=(0, 10))
    numbers(b, P[2], at=(0, 10), size="tiny", mark=lambda i, j: i == j)
    numbers(c, M, at=(0, 10), size="tiny", mark=lambda i, j: i == j)
    for x, t in ((a, "N_2"), (b, r"N_2^{\mathsf T} N_2"), (c, "M")):
        x.label((5, -0.95), t, pos="center", size="footnotesize")
