"""A17, Chapter 7, fig:psdm-schur. Gaussian elimination on a positive definite matrix produces Schur complements.

M = [[4, 2, -2], [2, 5, 1], [-2, 1, 3]] with the corner A = (4), the block B = (2, -2) and the corner C. The method:
the program does the two steps of elimination with fractions, checks that after the first step the rows 2 and 3
hold S = C - B^T A^(-1) B = [[4, 2], [2, 2]], that the pivots are 4, 4 and 1, that their product is det M = 16, and
that the eigenvalues of M are positive.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure, style

M = [[Fr(4), Fr(2), Fr(-2)], [Fr(2), Fr(5), Fr(1)], [Fr(-2), Fr(1), Fr(3)]]


def step(X, k):
    Y = [row[:] for row in X]
    for i in range(k + 1, 3):
        f = Y[i][k] / Y[k][k]
        Y[i] = [Y[i][j] - f * Y[k][j] for j in range(3)]
    return Y


M1 = step(M, 0)
M2 = step(M1, 1)
A, B, C = M[0][0], [M[0][1], M[0][2]], [[M[1][1], M[1][2]], [M[2][1], M[2][2]]]
S = [[C[i][j] - B[i] * B[j] / A for j in range(2)] for i in range(2)]
assert S == [[4, 2], [2, 2]]
assert [[M1[i][j] for j in (1, 2)] for i in (1, 2)] == S
assert M1[1][0] == M1[2][0] == 0 and M2[2][1] == 0
PIV = [M2[0][0], M2[1][1], M2[2][2]]
assert PIV == [4, 4, 1]
assert np.isclose(np.linalg.det(np.array(M, float)), 16) and PIV[0] * PIV[1] * PIV[2] == 16
assert np.all(np.linalg.eigvalsh(np.array(M, float)) > 0)

CELL = 0.42
STEP = 3 * CELL + 0.95

ALT = ("Three 3 by 3 matrices side by side, joined by arrows. The first is M with the entries 4, 2, -2; 2, 5, 1; "
       "-2, 1, 3; its top left cell A and its bottom right 2 by 2 corner C are shaded. The second is the matrix after "
       "one step of elimination, with zeros below the 4 and the Schur complement S with entries 4, 2; 2, 2 in the "
       "shaded corner. The third is the matrix after the second step, with the pivots 4, 4, 1 on the shaded "
       "diagonal.")


def fmt(x):
    return str(int(x)) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def grid(cv, x0, X, shade, name, tags=()):
    for i in range(3):
        for j in range(3):
            a, b = x0 + j * CELL, (2 - i) * CELL
            box = [(a, b), (a + CELL, b), (a + CELL, b + CELL), (a, b + CELL)]
            if (i, j) in shade:
                cv.region(box, color="accent", k=shade[(i, j)])
            cv.polygon(box, color="muted", width=style.CTRL)
            cv.label((a + CELL / 2, b + CELL / 2), fmt(X[i][j]), pos="center", size="footnotesize")
    cv.segment((x0 + CELL, 0), (x0 + CELL, 3 * CELL), color="ink", width=style.VECTOR)
    cv.segment((x0, 2 * CELL), (x0 + 3 * CELL, 2 * CELL), color="ink", width=style.VECTOR)
    cv.label((x0 + 1.5 * CELL, -0.06), name, pos="below", size="footnotesize")
    for p, t, w in tags:
        cv.label(p, t, pos=w, size="footnotesize", color="accent")


CORNER = {(1, 1): 0.75, (1, 2): 0.75, (2, 1): 0.75, (2, 2): 0.75}


@figure("a17-psdm-schur", size=(FULL, 1.75), alt=ALT)
def schur(cv):
    grid(cv, 0, M, {(0, 0): 0.55, **CORNER}, r"M", [((0, 2.5 * CELL), r"A", "left"), ((2 * CELL, 3 * CELL), r"B", "above"),
                                              ((3 * CELL, CELL), r"C", "right")])
    grid(cv, STEP, M1, CORNER, r"\text{step } 1", [((STEP + 3 * CELL, CELL), r"S", "right")])
    grid(cv, 2 * STEP, M2, {(0, 0): 0.55, (1, 1): 0.55, (2, 2): 0.55}, r"\text{step } 2")
    for k in range(2):
        x = k * STEP + 3 * CELL
        cv.arrow((x + 0.3, 1.5 * CELL), (x + STEP - 3 * CELL - 0.3, 1.5 * CELL), color="ink",
                 width=style.VECTOR)
