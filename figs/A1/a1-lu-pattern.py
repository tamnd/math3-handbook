"""A1, Chapter 3, fig:lu-pattern. The nonzero entries of the second-difference matrix and of its factors.

K is the 10 by 10 matrix with 2 on the diagonal and -1 next to it. (a) K. (b) L. (c) U. (d) The inverse of K. The
method: the program factors K = LU by elimination without row exchanges in exact fractions, checks LU = K, that L has
one diagonal below the main one and U one above, and that every entry of the inverse, min(i, j)(n + 1 - max(i, j))
/ (n + 1), is nonzero; it checks this formula against K times it. A filled square is a nonzero entry.
"""

from fractions import Fraction

from c3kit import mul

from mhb.figlib import FULL, figure, style

N = 10
K = [[Fraction(2 if i == j else -1 if abs(i - j) == 1 else 0) for j in range(N)] for i in range(N)]


def lu(A):
    n = len(A)
    U = [row[:] for row in A]
    L = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(k + 1, n):
            L[i][k] = U[i][k] / U[k][k]
            U[i] = [a - L[i][k] * b for a, b in zip(U[i], U[k], strict=True)]
    return L, U


L, U = lu(K)
assert mul(L, U) == K
assert all(L[i][j] == 0 for i in range(N) for j in range(N) if not (i == j or i == j + 1))
assert all(U[i][j] == 0 for i in range(N) for j in range(N) if not (j == i or j == i + 1))
assert all(L[i + 1][i] == Fraction(-(i + 1), i + 2) for i in range(N - 1))
KINV = [[Fraction(min(i, j) * (N + 1 - max(i, j)), N + 1) for j in range(1, N + 1)] for i in range(1, N + 1)]
assert mul(K, KINV) == [[int(i == j) for j in range(N)] for i in range(N)]
assert all(x != 0 for row in KINV for x in row)
PANELS = [(K, "$K$"), (L, "$L$"), (U, "$U$"), (KINV, "$K^{-1}$")]


ALT = ("Four 10 by 10 squares, with the nonzero entries as filled cells. (a) K: a band of three diagonals. (b) L: "
       "the main diagonal and the one below it. (c) U: the main diagonal and the one above it. (d) K inverse: every "
       "cell filled.")


@figure("a1-lu-pattern", size=(FULL, 1.6), panels=4, alt=ALT)
def lu_pattern(*panels):
    for c, (M, words) in zip(panels, PANELS, strict=True):
        for i in range(N):
            for j in range(N):
                if M[i][j] != 0:
                    c.region([(j, -i), (j + 1, -i), (j + 1, -i - 1), (j, -i - 1)], color="accent", k=0.5)
        c.polygon([(0, 0), (N, 0), (N, -N), (0, -N)], color="ink", width=style.CTRL)
        c.caption = words
