"""A17, Chapter 3, fig:majz-birkhoff. A doubly stochastic matrix of size three as a convex combination of three
permutation matrices.

D = [[1/2, 1/4, 1/4], [1/2, 1/2, 0], [0, 1/4, 3/4]] = 1/2 I + 1/4 P + 1/4 Q, where P belongs to the permutation 1 to 2,
2 to 1, 3 to 3 and Q to 1 to 3, 2 to 1, 3 to 2 (the entry (i, sigma(i)) is 1). Each matrix is a 3 by 3 grid, and a
cell holds a shaded square whose area is the entry. The method: the program checks in exact fractions that D is
doubly stochastic and that the three permutation matrices with the weights 1/2, 1/4 and 1/4 add up to D.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure


def pm(sigma):
    M = np.zeros((3, 3), dtype=object) * Fr(1)
    for i, j in enumerate(sigma):
        M[i, j] = Fr(1)
    return M


D = np.array([[Fr(1, 2), Fr(1, 4), Fr(1, 4)], [Fr(1, 2), Fr(1, 2), Fr(0)], [Fr(0), Fr(1, 4), Fr(3, 4)]], dtype=object)
PARTS = [(Fr(1, 2), pm([0, 1, 2])), (Fr(1, 4), pm([1, 0, 2])), (Fr(1, 4), pm([2, 0, 1]))]
assert all(sum(D[i, :]) == 1 and sum(D[:, i]) == 1 for i in range(3))
assert (sum(w * M for w, M in PARTS) == D).all()

C = 0.62           # the side of a cell
STEP = 3 * C + 1.15  # the distance between two grids

ALT = ("Four 3 by 3 grids in a row, joined by the signs equals, plus and plus, with the weights 1/2, 1/4 and 1/4 "
       "before the last three. In the first grid, the matrix D, each cell holds a shaded square whose area is the "
       "entry: half squares on the diagonal and below it in rows 1 and 2, quarter squares at the places (1, 2), "
       "(1, 3) and (3, 2), and a three quarter square at (3, 3). The other three grids are permutation matrices "
       "with full shaded cells: the diagonal; the places (1, 2), (2, 1) and (3, 3); and the places (1, 3), (2, 1) "
       "and (3, 2).")


def grid(cv, x0, M):
    for i in range(3):
        for j in range(3):
            a, b = x0 + j * C, (2 - i) * C
            cv.polygon([(a, b), (a + C, b), (a + C, b + C), (a, b + C)], color="muted")
            v = float(M[i, j])
            if v:
                s = C * np.sqrt(v) * 0.92
                cx, cy = a + C / 2, b + C / 2
                cv.region([(cx - s / 2, cy - s / 2), (cx + s / 2, cy - s / 2), (cx + s / 2, cy + s / 2),
                           (cx - s / 2, cy + s / 2)], color="accent", k=0.45, edge="accent")


@figure("a17-majz-birkhoff", size=(FULL, 1.5), alt=ALT)
def birkhoff(cv):
    grid(cv, 0, D)
    cv.label((1.5 * C, -0.05), "D", pos="below", size="footnotesize")
    for k, (w, M) in enumerate(PARTS):
        x0 = (k + 1) * STEP
        grid(cv, x0, M)
        sign = "=" if k == 0 else "+"
        cv.label((x0 - 0.78, 1.5 * C), sign, pos="center")
        cv.label((x0 - 0.3, 1.5 * C), rf"\tfrac{{{w.numerator}}}{{{w.denominator}}}", pos="center",
                 size="footnotesize")
