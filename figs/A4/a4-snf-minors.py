"""A4, Chapter 9, fig:snf-minors. The Smith normal form of A = [[4, 2, 6], [4, 2, 7], [4, 8, 3]] from its minors.

The program computes the nine 2 by 2 minors (rows i < i', columns j < j') and the determinant, takes the gcds
Delta_1 = 1, Delta_2 = 2, Delta_3 = 24, and checks that the quotients 1, 2, 12 are the diagonal of the Smith normal
form found in fig:snf-opening.
"""

from itertools import combinations
from math import gcd

from mhb.figlib import FULL, figure

A = [[4, 2, 6], [4, 2, 7], [4, 8, 3]]
PAIRS = list(combinations(range(3), 2))
M2 = [[A[i][j] * A[k][l] - A[i][l] * A[k][j] for (j, l) in PAIRS] for (i, k) in PAIRS]
DET = (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
       + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))


def g(xs):
    out = 0
    for x in xs:
        out = gcd(out, x)
    return out


D1, D2, D3 = g(x for r in A for x in r), g(x for r in M2 for x in r), abs(DET)
assert [x for r in M2 for x in r] == [0, 4, 2, 24, -12, -42, 24, -16, -50]
assert (D1, D2, DET) == (1, 2, -24)
assert (D1, D2 // D1, D3 // D2) == (1, 2, 12)

ALT = ("Three grids. Left: the nine entries of A, with the label Delta 1 = 1. Middle: the nine 2 by 2 minors 0, 4, 2; "
       "24, -12, -42; 24, -16, -50, with the label Delta 2 = 2. Right: one cell with the determinant -24, with the label "
       "Delta 3 = 24. Below the three grids: d 1 = 1, d 2 = 2 and d 3 = 12.")

S = 0.36


def grid(c, m, x0, y0):
    for i, row in enumerate(m):
        for j, v in enumerate(row):
            x, y = x0 + j * S, y0 - (i + 1) * S
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4)
            c.label((x + S / 2, y + S / 2), str(v), pos="center", size="footnotesize", gap=0)


@figure("a4-snf-minors", size=(FULL * 0.95, 1.85), alt=ALT)
def minors(c):
    xs = [0.0, 1.75, 3.6]
    grid(c, A, xs[0], 0.0)
    grid(c, M2, xs[1], 0.0)
    grid(c, [[DET]], xs[2], -S)
    tops = [r"\Delta_1 = 1", r"\Delta_2 = 2", r"\Delta_3 = 24"]
    bottoms = ["d_1 = 1", "d_2 = 2/1 = 2", "d_3 = 24/2 = 12"]
    widths = [3 * S, 3 * S, S]
    for x, w, top, bot in zip(xs, widths, tops, bottoms):
        c.label((x + w / 2, 0.05), top, pos="above", size="footnotesize")
        c.label((x + w / 2, -3 * S - 0.12), bot, pos="below", size="footnotesize", color="accent")
