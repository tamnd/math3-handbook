"""A6, Chapter 8, fig:talg-fitting. The Fitting ideals of the group with presentation matrix [[2, 0, 6], [0, 4, 2]].

Left: the matrix A. Middle: the three 2 by 2 minors [ij], one for the columns i and j, with their values 8, 4 and -24,
and the entries of A. Right: the ideals Fitt_0 = (4), Fitt_1 = (2), Fitt_2 = Z, and M = Z/2 + Z/2. The
accent colour marks the minor 4 and the entry 2 that generate the ideals. The program computes the minors and the
gcds, and checks d_1 = 2 and d_1 d_2 = 4.
"""

from itertools import combinations
from math import gcd

from mhb.figlib import FULL, figure

A = [[2, 0, 6], [0, 4, 2]]
MINORS = {(i, j): A[0][i] * A[1][j] - A[0][j] * A[1][i] for i, j in combinations(range(3), 2)}
assert list(MINORS.values()) == [8, 4, -24]
F0 = 0
for m in MINORS.values():
    F0 = gcd(F0, m)
F1 = 0
for row in A:
    for x in row:
        F1 = gcd(F1, x)
assert (F0, F1) == (4, 2)
D1, D2 = F1, F0 // F1
assert (D1, D2) == (2, 2)

ALT = ("Left: the 2 by 3 matrix A with the rows 2, 0, 6 and 0, 4, 2. Middle: the three 2 by 2 minors, named 12, 13 and 23 in brackets, for the "
       "columns 1 and 2, 1 and 3, and 2 and 3, with the values 8, 4 and minus 24, and below them the entries of A "
       "with gcd 2. Right: Fitt 0 equals the ideal of 4, Fitt 1 equals the ideal of 2, Fitt 2 "
       "equals Z, and M is Z mod 2 plus Z mod 2. The minor 4 and the gcd 2 are in the accent colour.")


@figure("a6-talg-fitting", size=(FULL, 1.8), alt=ALT)
def fitting(c):
    for i, row in enumerate(A):
        for j, x in enumerate(row):
            c.label((0.55 * j, -0.6 * i), str(x), pos="center", size="footnotesize")
    for x, d in ((-0.35, 0.1), (1.45, -0.1)):
        c.path([(x + d, 0.3), (x, 0.3), (x, -0.9), (x + d, -0.9)], width=0.6)
    c.label((-0.45, -0.3), "A =", pos="left", size="footnotesize")

    x0 = 2.2
    for k, ((i, j), m) in enumerate(MINORS.items()):
        hot = m == F0
        c.label((x0, 0.35 - 0.42 * k), rf"[{i + 1}{j + 1}] = {m}", pos="right", size="footnotesize",
                color="accent" if hot else "ink")
    c.label((x0, -0.95), r"\gcd(2, 0, 6, 0, 4, 2) = 2", pos="right", size="footnotesize", color="accent")

    x1 = 5.4
    c.label((x1, 0.35), r"\operatorname{Fitt}_0 = (4)", pos="right", size="footnotesize")
    c.label((x1, -0.1), r"\operatorname{Fitt}_1 = (2)", pos="right", size="footnotesize")
    c.label((x1, -0.55), r"\operatorname{Fitt}_2 = \mathbb{Z}", pos="right", size="footnotesize")
    c.label((x1, -1.05), r"M \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2", pos="right", size="footnotesize")
