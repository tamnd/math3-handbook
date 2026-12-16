"""A4, Chapter 10, fig:canf-presentation. From xI - A to its Smith normal form and to the module V_A.

A = [[0, 0, 1], [-2, 3, 0], [-2, 2, 1]]. The entry -1 of xI - A is a unit, so the first invariant factor is 1. After
it is cleared, the 2 x 2 block [[x - 3, 2], [-2, x^2 - x + 2]] has the unit entry 2 and the determinant
x^3 - 4x^2 + 5x - 2 = (x - 1)^2 (x - 2). The method: the program does the polynomial arithmetic with numpy, checks
the row and column steps of the example entry by entry, checks that the determinant of the block is the
characteristic polynomial of A, and checks the relation A^3 v = 4 A^2 v - 5 Av + 2 v for v = e3.
"""

import numpy as np
from numpy.polynomial import polynomial as P

from mhb.figlib import FULL, figure

A = np.array([[0, 0, 1], [-2, 3, 0], [-2, 2, 1]])
X = np.array([0, 1])                                         # the polynomial x, low degree first


def entry(i, j):
    """The entry (i, j) of xI - A as coefficients, low degree first."""
    return P.polysub(X if i == j else np.array([0]), np.array([A[i, j]]))


def same(f, g):
    return np.allclose(P.polysub(f, g), 0)


M = [[entry(i, j) for j in range(3)] for i in range(3)]
assert same(M[0][2], [-1])                                   # the unit at the top right
M = [[r[2], r[1], r[0]] for r in M]                          # swap the first and the last column
M[2] = [P.polyadd(M[2][j], P.polymul([-1, 1], M[0][j])) for j in range(3)]
M = [[r[0], r[1], P.polyadd(r[2], P.polymul(X, r[0]))] for r in M]
assert same(M[0][1], [0]) and same(M[0][2], [0]) and same(M[1][0], [0]) and same(M[2][0], [0])
assert same(M[1][1], [-3, 1]) and same(M[1][2], [2]) and same(M[2][1], [-2]) and same(M[2][2], [2, -1, 1])
DET = P.polysub(P.polymul(M[1][1], M[2][2]), P.polymul(M[1][2], M[2][1]))
assert same(DET, [-2, 5, -4, 1])
assert same(DET, P.polymul(P.polymul([-1, 1], [-1, 1]), [-2, 1]))
assert [round(a) for a in np.poly(A)] == [1, -4, 5, -2]
v = np.array([0, 0, 1])
assert list(A @ A @ A @ v) == list(4 * A @ A @ v - 5 * A @ v + 2 * v)

XA = [["x", "0", "-1"], ["2", "x - 3", "0"], ["2", "-2", "x - 1"]]
D = [["1", "0", "0"], ["0", "1", "0"], ["0", "0", "(x - 1)^2 (x - 2)"]]

ALT = ("Three panels. Left: the 3 by 3 matrix x I minus A, with rows x, 0, minus 1; 2, x minus 3, 0; 2, minus 2, "
       "x minus 1, and the entry minus 1 shaded. Middle: the diagonal matrix 1, 1, (x minus 1) squared times "
       "(x minus 2). Right: three dots v, A v, A squared v in a row, joined by arrows labelled x, and under them "
       "the relation x times A squared v equals 4 A squared v minus 5 A v plus 2 v.")

S = 0.42


def grid(c, m, widths, shade):
    xs = [0.0]
    for w in widths:
        xs.append(xs[-1] + w)
    n = len(m)
    for i, j in shade:
        c.region([(xs[j], -i * S), (xs[j + 1], -i * S), (xs[j + 1], -(i + 1) * S), (xs[j], -(i + 1) * S)],
                 color="accent", edge="accent")
    c.polygon([(0, 0), (xs[-1], 0), (xs[-1], -n * S), (0, -n * S)], color="muted", width=0.4)
    for i in range(n):
        for j in range(n):
            v = m[i][j]
            c.label(((xs[j] + xs[j + 1]) / 2, -(i + 0.5) * S), v, pos="center",
                    size="scriptsize" if v == "0" else "footnotesize", color="muted" if v == "0" else "ink", gap=0)


@figure("a4-canf-presentation", size=(FULL, 1.75), panels=3, ratios=[1.2, 1.5, 1.3], alt=ALT)
def presentation(c1, c2, c3):
    grid(c1, XA, [S, 0.62, 0.62], [(0, 2)])
    c1.caption = "$xI - A$"
    grid(c2, D, [S, S, 1.45], [(2, 2)])
    c2.caption = r"$\text{Smith normal form}$"
    pts = [(0, -0.5 * S), (0.65, -0.5 * S), (1.3, -0.5 * S)]
    for p, name in zip(pts, ["v", "Av", "A^2 v"]):
        c3.point(p, color="accent" if name == "A^2 v" else "ink")
        c3.label(p, name, pos="above", size="footnotesize")
    for p, q in zip(pts, pts[1:]):
        c3.arrow((p[0] + 0.08, p[1]), (q[0] - 0.08, q[1]), color="muted", width=0.6)
        c3.label(((p[0] + q[0]) / 2, p[1]), "x", pos="below", size="scriptsize", color="muted")
    c3.label((0.65, -2.4 * S), "x \\cdot A^2 v = 4A^2 v - 5Av + 2v", pos="center", size="scriptsize")
    c3.caption = r"$V_A \cong \mathbb{Q}[x]/\big((x - 1)^2 (x - 2)\big)$"
