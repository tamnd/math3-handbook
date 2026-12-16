"""A4, Chapter 10, fig:canf-opening. One matrix A and its three forms.

A = [[0, 0, 1], [-2, 3, 0], [-2, 2, 1]]. The Smith normal form of xI - A over Q[x] is diag(1, 1, (x - 1)^2 (x - 2)),
the rational canonical form is the companion matrix of x^3 - 4x^2 + 5x - 2, and the Jordan form is J_2(1) + J_1(2).
The method: the program checks that the characteristic polynomial is x^3 - 4x^2 + 5x - 2, that (A - I)(A - 2I) is not
0 while (A - I)^2 (A - 2I) is 0, so that there is one invariant factor, that A P = P C for the Krylov basis
P = (e3, A e3, A^2 e3), and that A and the Jordan matrix have the same ranks of (M - I)^k and (M - 2I)^k.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[0, 0, 1], [-2, 3, 0], [-2, 2, 1]])
C = np.array([[0, 0, 2], [1, 0, -5], [0, 1, 4]])
J = np.array([[1, 1, 0], [0, 1, 0], [0, 0, 2]])
I3 = np.eye(3, dtype=int)
assert [round(a) for a in np.poly(A)] == [1, -4, 5, -2]
assert (((A - I3) @ (A - 2 * I3)) != 0).any()
assert not ((A - I3) @ (A - I3) @ (A - 2 * I3)).any()
e3 = np.array([0, 0, 1])
P = np.column_stack([e3, A @ e3, A @ A @ e3])
assert round(np.linalg.det(P)) == -2
assert (A @ P == P @ C).all()
for lam in (1, 2):
    for k in (1, 2, 3):
        Ak = np.linalg.matrix_power(A - lam * I3, k)
        Jk = np.linalg.matrix_power(J - lam * I3, k)
        assert np.linalg.matrix_rank(Ak) == np.linalg.matrix_rank(Jk)

D = [["1", "0", "0"], ["0", "1", "0"], ["0", "0", "(x - 1)^2 (x - 2)"]]

ALT = ("Four 3 by 3 grids in a row. Left, A, with rows 0, 0, 1; minus 2, 3, 0; minus 2, 2, 1. Second, the Smith form "
       "of x I minus A: a diagonal 1, 1, (x minus 1) squared times (x minus 2), with the last entry shaded. Third, the "
       "companion matrix with ones below the diagonal and the last column 2, minus 5, 4, shaded as one block. Right, "
       "the Jordan form with a shaded 2 by 2 block with rows 1, 1 and 0, 1, and a shaded 1 by 1 block 2.")

S = 0.42


def grid(c, m, widths, shade):
    """Draw the matrix m with the column widths, and shade the square blocks [(start, size), ...]."""
    xs = [0.0]
    for w in widths:
        xs.append(xs[-1] + w)
    n = len(m)
    for at, k in shade:
        a, b = xs[at], xs[at + k]
        c.region([(a, -at * S), (b, -at * S), (b, -(at + k) * S), (a, -(at + k) * S)], color="accent",
                 edge="accent")
    c.polygon([(0, 0), (xs[-1], 0), (xs[-1], -n * S), (0, -n * S)], color="muted", width=0.4)
    for i in range(n):
        for j in range(len(m[i])):
            v = str(m[i][j])
            ctr = ((xs[j] + xs[j + 1]) / 2, -(i + 0.5) * S)
            c.label(ctr, v, pos="center", size="scriptsize" if v == "0" else "footnotesize",
                    color="muted" if v == "0" else "ink", gap=0)


@figure("a4-canf-opening", size=(FULL, 1.75), panels=4, ratios=[1, 1.75, 1, 1], alt=ALT)
def opening(c1, c2, c3, c4):
    grid(c1, A.tolist(), [S] * 3, [])
    c1.caption = "$A$"
    grid(c2, D, [S, S, 1.45], [(2, 1)])
    c2.caption = r"$\text{Smith form of } xI - A$"
    grid(c3, C.tolist(), [S] * 3, [(0, 3)])
    c3.caption = r"$C\big((x - 1)^2 (x - 2)\big)$"
    grid(c4, J.tolist(), [S] * 3, [(0, 2), (2, 1)])
    c4.caption = r"$J_2(1) \oplus J_1(2)$"
