"""A3, Chapter 8, fig:fab-smith-steps. The Smith form of a 3 by 3 matrix of integers, step by step.

The matrix A has rows (2, 4, 4), (-6, 6, 12), (10, -4, -16). Each panel shows the matrix after a group of row and
column operations; the shaded cells are the nonzero entries off the diagonal, and they shrink in size and number until
the diagonal form diag(2, 6, 12) is left. The program performs the operations and checks every panel, and checks that
the products of the diagonal entries agree with the gcds of the minors of A: 2, 12 and 144.
"""

from itertools import combinations
from math import gcd

from mhb.figlib import FULL, figure

A = [[2, 4, 4], [-6, 6, 12], [10, -4, -16]]


def row(m, r, s, t):
    m = [list(x) for x in m]
    m[r] = [a + t * b for a, b in zip(m[r], m[s])]
    return m


def col(m, c, s, t):
    m = [list(x) for x in m]
    for x in m:
        x[c] += t * x[s]
    return m


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def minors_gcd(m, k):
    g = 0
    for rs in combinations(range(3), k):
        for cs in combinations(range(3), k):
            g = gcd(g, det([[m[i][j] for j in cs] for i in rs]))
    return g


S1 = col(col(row(row(A, 1, 0, 3), 2, 0, -5), 1, 0, -2), 2, 0, -2)
assert S1 == [[2, 0, 0], [0, 18, 24], [0, -24, -36]]
S2 = row(S1, 2, 1, 1)
assert S2 == [[2, 0, 0], [0, 18, 24], [0, -6, -12]]
S3 = row(S2, 1, 2, 3)
S3[1], S3[2] = S3[2], S3[1]
assert S3 == [[2, 0, 0], [0, -6, -12], [0, 0, -12]]
S4 = col(S3, 2, 1, -2)
S4 = [S4[0], [-x for x in S4[1]], [-x for x in S4[2]]]
assert S4 == [[2, 0, 0], [0, 6, 0], [0, 0, 12]]
assert [minors_gcd(A, k) for k in (1, 2, 3)] == [2, 2 * 6, 2 * 6 * 12]
STEPS = [A, S1, S2, S3, S4]

ALT = ("Five three by three grids of numbers in a row, joined by arrows. The first is the matrix with rows 2 4 4, -6 6 12, "
       "10 -4 -16. The next is 2 0 0, 0 18 24, 0 -24 -36. Then 2 0 0, 0 18 24, 0 -6 -12. Then 2 0 0, 0 -6 -12, 0 0 -12. "
       "The last is the diagonal matrix 2, 6, 12. The nonzero entries off the diagonal are shaded, and their number falls "
       "to zero. The arrows carry the step numbers 1 to 4.")

GAP = 1.6


@figure("a3-fab-smith-steps", size=(FULL, 1.45), alt=ALT)
def steps(c):
    for n, m in enumerate(STEPS):
        x0 = n * (3 + GAP)
        for i in range(3):
            for j in range(3):
                x, y = x0 + j, 2 - i
                if i != j and m[i][j] != 0:
                    c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="series2", k=0.7)
                c.label((x + 0.5, y + 0.5), str(m[i][j]), pos="center", size="scriptsize")
        c.polygon([(x0, 0), (x0 + 3, 0), (x0 + 3, 3), (x0, 3)], color="muted", width=0.5)
        if n < len(STEPS) - 1:
            c.arrow((x0 + 3.15, 1.5), (x0 + 3 + GAP - 0.15, 1.5), color="series1", width=0.8)
    for n in range(4):
        x0 = n * (3 + GAP) + 3 + GAP / 2
        c.label((x0, 1.5), f"({n + 1})", pos="above", size="scriptsize", color="series1")
