"""A6, Chapter 3, fig:proj-columns. The ring M_2(k) as the sum of its two columns.

A matrix A is A e11 + A e22, where e11 and e22 are the two diagonal matrix units: A e11 keeps the first column of A
and A e22 the second. So M_2(k) = M_2(k) e11 + M_2(k) e22 as left modules, and each summand is the module k^2 of
columns, on which a matrix B acts by B times the column. The program checks, on random integer matrices, that
e11 and e22 are idempotents with e11 + e22 = 1 and e11 e22 = 0, that A = A e11 + A e22, that A e11 has a zero second
column and A e22 a zero first column, and that left multiplication by B acts on the first column of A e11 as B
acts on a vector of k^2.
"""

import numpy as np

from mhb.figlib import FULL, figure

E11 = np.array([[1, 0], [0, 0]])
E22 = np.array([[0, 0], [0, 1]])
I2 = np.eye(2, dtype=int)
assert (E11 @ E11 == E11).all() and (E22 @ E22 == E22).all()
assert (E11 + E22 == I2).all() and (E11 @ E22 == 0).all()
rng = np.random.default_rng(3)
for _ in range(50):
    A, B = rng.integers(-9, 10, (2, 2)), rng.integers(-9, 10, (2, 2))
    assert (A @ E11 + A @ E22 == A).all()
    assert ((A @ E11)[:, 1] == 0).all() and ((A @ E22)[:, 0] == 0).all()
    assert ((B @ (A @ E11))[:, 0] == B @ A[:, 0]).all()

ALT = ("Three 2 by 2 matrices in a row. The first has entries a, b, c, d, with the first column a, c tinted in one "
       "colour and the second column b, d tinted in a second colour. An equals sign, then the matrix with first "
       "column a, c and zeros in the second column, then a plus sign, then the matrix with zeros in the first column "
       "and b, d in the second. Above the three matrices stand A, A e 1 1 and A e 2 2. Under them stand M 2 of k, M "
       "2 of k times e 1 1, and M 2 of k times e 2 2, and each of the last two is marked as isomorphic to k squared.")

DX, DY = 0.55, 0.5          # the gap between the columns and between the rows of a matrix


def matrix(c, x0, entries, tint):
    """A 2 by 2 matrix with its centre at (x0, 0); entries row by row; tint[j] is the colour of column j or None."""
    for j in range(2):
        xj = x0 + (j - 0.5) * DX
        if tint[j]:
            c.region([(xj - 0.24, -0.45), (xj + 0.24, -0.45), (xj + 0.24, 0.45), (xj - 0.24, 0.45)], color=tint[j])
        for i in range(2):
            e = entries[i][j]
            c.label((xj, (0.5 - i) * DY), e, pos="center", color="muted" if e == "0" else "ink")
    w, h = DX / 2 + 0.38, 0.55
    for s in (-1, 1):
        x = x0 + s * w
        c.path([(x - s * 0.1, h), (x, h - 0.12), (x, -h + 0.12), (x - s * 0.1, -h)], color="ink", width=0.6,
               smooth=True)


@figure("a6-proj-columns", size=(FULL, 1.3), alt=ALT)
def columns(c):
    X = (0.0, 2.2, 4.4)
    matrix(c, X[0], [["a", "b"], ["c", "d"]], ("series1", "series2"))
    matrix(c, X[1], [["a", "0"], ["c", "0"]], ("series1", None))
    matrix(c, X[2], [["0", "b"], ["0", "d"]], (None, "series2"))
    c.label((1.1, 0.0), "=", pos="center")
    c.label((3.3, 0.0), "+", pos="center")
    c.label((X[0], -0.95), r"M_2(k)", pos="center")
    c.label((X[1], -0.95), r"M_2(k)\,e_{11} \cong k^2", pos="center", color="series1")
    c.label((X[2], -0.95), r"M_2(k)\,e_{22} \cong k^2", pos="center", color="series2")
    c.label((X[1], 0.85), r"A\,e_{11}", pos="center", color="series1", size="footnotesize")
    c.label((X[2], 0.85), r"A\,e_{22}", pos="center", color="series2", size="footnotesize")
    c.label((X[0], 0.85), r"A", pos="center", size="footnotesize")
