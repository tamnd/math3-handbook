"""A9, Chapter 1, fig:lalg-so4. The six basis matrices of so_4.

With M_ab = E_ba - E_ab, the top row shows P_1 = M_23, P_2 = M_31, P_3 = M_12 and the bottom row Q_i = M_i4, each as
a 4 x 4 grid with its two nonzero entries. The program checks the brackets of the caption: X_i = (P_i + Q_i)/2 and
Y_i = (P_i - Q_i)/2 satisfy [X_i, X_j] = X_k and [Y_i, Y_j] = Y_k for (i, j, k) cyclic, and [X_i, Y_j] = 0.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure, tint


def M(a, b):
    m = np.zeros((4, 4), dtype=object)
    m[:, :] = Fr(0)
    m[b - 1, a - 1] = Fr(1)
    m[a - 1, b - 1] = Fr(-1)
    return m


def br(x, y):
    return x.dot(y) - y.dot(x)


P = [M(2, 3), M(3, 1), M(1, 2)]
Q = [M(1, 4), M(2, 4), M(3, 4)]
X = [(p + q) / 2 for p, q in zip(P, Q)]
Y = [(p - q) / 2 for p, q in zip(P, Q)]
for i in range(3):
    j, k = (i + 1) % 3, (i + 2) % 3
    assert (br(P[i], P[j]) == P[k]).all() and (br(P[i], Q[j]) == Q[k]).all() and (br(Q[i], Q[j]) == P[k]).all()
    assert (br(X[i], X[j]) == X[k]).all() and (br(Y[i], Y[j]) == Y[k]).all()
    assert not br(P[i], Q[i]).any()
for i in range(3):
    for j in range(3):
        assert not br(X[i], Y[j]).any()

ALT = ("Six 4 by 4 grids in two rows. Top row: P_1, P_2, P_3, each with a 1 and a -1 in the upper left 3 by 3 "
       "corner, placed symmetrically about the diagonal. Bottom row: Q_1, Q_2, Q_3, each with a -1 in the last "
       "column and a 1 in the last row. All other cells are empty.")


def grid(c, m, x0, y0, title):
    s = 0.25
    for i in range(4):
        for j in range(4):
            x, y = x0 + j * s, y0 + (3 - i) * s
            v = m[i, j]
            fill = tint("accent", 0.55) if v == 1 else tint("accent", 0.8) if v == -1 else "white"
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color="muted", width=0.4)
            if v:
                c.label((x + s / 2, y + s / 2), str(v), pos="center", size="scriptsize")
    c.label((x0 + 2 * s, y0 + 4 * s), title, pos="above", size="footnotesize")


@figure("a9-lalg-so4", size=(FULL, 2.6), alt=ALT)
def so4(c):
    for k in range(3):
        grid(c, P[k], 1.4 * k, 1.5, f"P_{k + 1}")
        grid(c, Q[k], 1.4 * k, 0, f"Q_{k + 1}")
