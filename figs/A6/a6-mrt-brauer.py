"""A6, Chapter 14, fig:mrt-brauer. The simple finite dimensional algebras over R in their three Morita classes.

Three columns, headed R, C and H, list M_n(D) for n = 1, 2, 3 with the dimensions n^2 dim D over R: 1, 4, 9; 2, 8, 18;
4, 16, 36. The columns of R and H are drawn in the accent colour, as their algebras are central over R, and under each
column stands the center: R, C, R. The program models M_n(D) by (n, dim D), checks the dimensions, and computes the
center of M_n(D) from the rule Z(M_n(D)) = Z(D) with dim Z(R) = 1, dim Z(C) = 2, dim Z(H) = 1. It checks the last
by computing the center of H as the common kernel of x -> ix - xi and x -> jx - xj in the basis 1, i, j, k.
"""

import numpy as np

from mhb.figlib import FULL, figure


def qmul(x, y):
    a0, a1, a2, a3 = x
    b0, b1, b2, b3 = y
    return np.array([a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3, a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
                     a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1, a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0])


E = np.eye(4)
assert np.allclose(qmul(E[1], E[2]), E[3]) and np.allclose(qmul(E[1], E[1]), -E[0])
COMM = np.vstack([np.array([qmul(g, e) - qmul(e, g) for e in E]).T for g in (E[1], E[2])])
CENTER_H = 4 - np.linalg.matrix_rank(COMM)
assert CENTER_H == 1
DIM = {r"\mathbb{R}": 1, r"\mathbb{C}": 2, r"\mathbb{H}": 4}
ZDIM = {r"\mathbb{R}": 1, r"\mathbb{C}": 2, r"\mathbb{H}": CENTER_H}
CENTRAL = [d for d in DIM if ZDIM[d] == 1]
assert CENTRAL == [r"\mathbb{R}", r"\mathbb{H}"]
TABLE = {d: [n * n * DIM[d] for n in (1, 2, 3)] for d in DIM}
assert TABLE == {r"\mathbb{R}": [1, 4, 9], r"\mathbb{C}": [2, 8, 18], r"\mathbb{H}": [4, 16, 36]}
CENTER = {r"\mathbb{R}": r"\mathbb{R}", r"\mathbb{C}": r"\mathbb{C}", r"\mathbb{H}": r"\mathbb{R}"}

ALT = ("Three columns headed R, C and H. Each lists D, M 2 of D and M 3 of D with their dimensions over R: 1, 4, 9 "
       "under R; 2, 8, 18 under C; 4, 16, 36 under H. The R and H columns are in the accent colour. Under the "
       "columns stand their centers: R, C and R.")


@figure("a6-mrt-brauer", size=(FULL, 2.0), alt=ALT)
def brauer(c):
    for k, d in enumerate(DIM):
        x = 1.8 * k
        col = "accent" if d in CENTRAL else "ink"
        c.label((x, 0.5), rf"[{d}]", pos="center", color=col)
        for n, dim in zip((1, 2, 3), TABLE[d]):
            name = d if n == 1 else rf"M_{n}({d})"
            c.label((x, 0.5 - 0.4 * n), rf"{name}\ ({dim})", pos="center", size="footnotesize", color=col)
        c.label((x, -1.25), rf"Z = {CENTER[d]}", pos="center", size="footnotesize", color="muted")
