"""A1, Chapter 7, fig:cofactor-expansion. Expansion of a 3 by 3 determinant along row 1.

A = [[2, 1, 3], [0, 4, 1], [5, 2, 0]]. In panel j the row 1 and the column j are shaded; the four entries left form
the minor M_1j. The method: the program computes the minors -2, -5, -20 by the 2 by 2 formula, the sum
2 (-2) - 1 (-5) + 3 (-20) = -59, and checks it against the six-term formula.
"""

import itertools

from c3kit import cells

from mhb.figlib import FULL, figure

A = [[2, 1, 3], [0, 4, 1], [5, 2, 0]]


def minor(M, i, j):
    rows = [r[:j] + r[j + 1:] for k, r in enumerate(M) if k != i]
    return rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]


def leibniz(M):
    total = 0
    for s in itertools.permutations(range(3)):
        sign = (-1) ** sum(s[i] > s[j] for i in range(3) for j in range(i + 1, 3))
        total += sign * M[0][s[0]] * M[1][s[1]] * M[2][s[2]]
    return total


MINORS = [minor(A, 0, j) for j in range(3)]
assert MINORS == [-2, -5, -20]
assert sum((-1) ** j * A[0][j] * MINORS[j] for j in range(3)) == leibniz(A) == -59


ALT = ("Three copies of the matrix. Each shades row 1 and one column, column 1, 2 and 3 in turn, with the shared "
       "corner entry darker. Under them: (a) +2 times minus 2, (b) minus 1 times minus 5, (c) +3 times minus 20.")


@figure("a1-cofactor-expansion", size=(FULL, 1.55), panels=3, alt=ALT)
def expansion(*cs):
    for j, c in enumerate(cs):
        c.view(-0.4, 3.4, -3.3, 0.4)
        shaded = {(0, k) for k in range(3)} | {(k, j) for k in range(3)}
        cells(c, A, at=(0, 0), tinted=shaded - {(0, j)}, strong={(0, j)})
        sign = "+" if j % 2 == 0 else "-"
        c.caption = rf"${sign}\,{A[0][j]} \cdot ({MINORS[j]})$"
