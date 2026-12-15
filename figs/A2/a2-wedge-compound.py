"""A2, Chapter 12, fig:wedge-compound. The matrix of the second exterior power of A is the table of its 2 by 2 minors.

A = [[1, 2, 0], [3, 1, 2], [0, 1, 1]]. The entry of the compound matrix in the row S and the column T (S, T two-element
subsets in the order 12, 13, 23) is the minor of A on the rows S and the columns T. The program computes the table in
integers, marks the entry for S = 12, T = 13 (the minor det [[1, 0], [3, 2]] = 2), and checks the product rule
C(AB) = C(A) C(B) for one integer matrix B, and det C(A) = (det A)^2.
"""

import itertools

from tpkit import table

from mhb.figlib import FULL, figure, tint

A = [[1, 2, 0], [3, 1, 2], [0, 1, 1]]
B = [[2, -1, 1], [0, 1, 3], [1, 1, -2]]
PAIRS = list(itertools.combinations(range(3), 2))


def det2(m, rows, cols):
    (i, k), (j, l) = rows, cols
    return m[i][j] * m[k][l] - m[i][l] * m[k][j]


def compound(m):
    return [[det2(m, s, t) for t in PAIRS] for s in PAIRS]


def mul(x, y):
    return [[sum(x[i][k] * y[k][j] for k in range(len(y))) for j in range(len(y[0]))] for i in range(len(x))]


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


C = compound(A)
assert C[0][1] == 2
assert compound(mul(A, B)) == mul(C, compound(B))
assert det3(C) == det3(A) ** 2
assert C == [[-5, 2, 4], [1, 1, 2], [3, 3, -1]]

ALT = ("Left: the 3 by 3 matrix A with rows 1 2 0, 3 1 2, 0 1 1; the four entries in rows 1 and 2 and columns 1 and 3 "
       "are shaded. Right: the 3 by 3 table of 2 by 2 minors with rows and columns labelled 12, 13, 23, with rows "
       "-5 2 4, 1 1 2, 3 3 -1; the entry in row 12 and column 13, equal to 2, is shaded.")


@figure("a2-wedge-compound", size=(FULL, 1.6), panels=2, alt=ALT)
def compound_fig(a, b):
    table(a, A, 0, 0, fill=lambda i, j, v: tint("accent", 0.7) if i in (0, 1) and j in (0, 2) else None,
          size="footnotesize")
    a.caption = r"$A$, rows $\{1,2\}$, columns $\{1,3\}$"
    table(b, C, 0, 0, fill=lambda i, j, v: tint("accent", 0.7) if (i, j) == (0, 1) else None, size="footnotesize")
    for k, (s, t) in enumerate(PAIRS):
        name = f"{s + 1}{t + 1}"
        b.label((-0.35, -k - 0.5), name, pos="center", size="scriptsize", color="muted")
        b.label((k + 0.5, 0.35), name, pos="center", size="scriptsize", color="muted")
    b.caption = r"$\Lambda^2 A$ in the basis $e_{12}, e_{13}, e_{23}$"
