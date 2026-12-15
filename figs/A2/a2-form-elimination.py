"""A2, Chapter 10, fig:form-elimination. Symmetric elimination on a 3 by 3 matrix, step by step.

The matrix of ex:form-elimination is A = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]. Step 1 clears row and column 1 with the
pivot 1. The new (2, 2) entry is 0 and the (3, 3) entry is -3, so step 2 swaps v_2 and v_3. Step 3 clears the last
off-diagonal pair with the pivot -3. The method: the program does each step as P^T M P with fractions, checks that
each matrix is symmetric, and checks the last one is diag(1, -3, 1/3) with det A = -1.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def congr(M, P):
    n = len(M)
    return [[sum(P[k][i] * M[k][l] * P[l][j] for k in range(n) for l in range(n)) for j in range(n)]
            for i in range(n)]


def eye():
    return [[Fr(int(i == j)) for j in range(3)] for i in range(3)]


A = [[Fr(v) for v in row] for row in [[1, 2, 3], [2, 4, 5], [3, 5, 6]]]
P1 = eye()
P1[0][1], P1[0][2] = -A[0][1] / A[0][0], -A[0][2] / A[0][0]
M1 = congr(A, P1)
assert M1 == [[1, 0, 0], [0, 0, -1], [0, -1, -3]]
S = [[Fr(v) for v in r] for r in [[1, 0, 0], [0, 0, 1], [0, 1, 0]]]
M2 = congr(M1, S)
assert M2 == [[1, 0, 0], [0, -3, -1], [0, -1, 0]]
P3 = eye()
P3[1][2] = -M2[1][2] / M2[1][1]
M3 = congr(M2, P3)
assert M3 == [[1, 0, 0], [0, -3, 0], [0, 0, Fr(1, 3)]]
for M in (A, M1, M2, M3):
    assert all(M[i][j] == M[j][i] for i in range(3) for j in range(3))
det = (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
       + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))
assert det == -1 == M3[0][0] * M3[1][1] * M3[2][2]

# for each panel: the matrix, the pivot (coloured) and the entries made zero by the step (grey)
STEPS = [
    (A, (0, 0), [], "$A$"),
    (M1, (0, 0), [(0, 1), (0, 2), (1, 0), (2, 0)], "clear row and column 1"),
    (M2, (1, 1), [], "swap $v_2$ and $v_3$"),
    (M3, (1, 1), [(1, 2), (2, 1)], "clear row and column 2"),
]

ALT = ("Four 3 by 3 matrices in a row. The first is A, with its top left entry 1 coloured. The second has zeros "
       "(grey) in the first row and column except the 1. The third has -3 coloured in the middle. The last is "
       "diagonal with entries 1, -3 and one third, and grey zeros where -1 was.")


def fmt(q):
    if q.denominator == 1:
        return str(q.numerator)
    s = "-" if q < 0 else ""
    return rf"{s}\tfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def matrix(cv, M, pivot, zeros):
    cv.view(-0.3, 3.3, -0.3, 3.3)
    for i in range(3):
        for j in range(3):
            p = (j + 0.5, 2.5 - i)
            if (i, j) == pivot:
                cv.point(p, r=6.5, color="accent", hollow=True)
                cv.label(p, fmt(M[i][j]), pos="center", color="accent")
            else:
                cv.label(p, fmt(M[i][j]), pos="center", color="muted" if (i, j) in zeros else "ink")
    for x, d in ((0, 0.18), (3, -0.18)):
        cv.path([(x + d, 0), (x, 0), (x, 3), (x + d, 3)], color="ink", width=0.6)


@figure("a2-form-elimination", size=(FULL, 1.45), panels=4, alt=ALT)
def elimination(*cvs):
    for cv, (M, pivot, zeros, cap) in zip(cvs, STEPS):
        matrix(cv, M, pivot, zeros)
        cv.caption = cap
