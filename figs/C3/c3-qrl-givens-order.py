"""C3, Chapter 4, fig:qrl-givens-order. The order in which Givens rotations make entries zero, for a Hessenberg
matrix of order 6 and for a full 6 by 4 matrix.

The program runs QR by rotations of adjacent rows on random matrices (numpy's default_rng(6)): for the Hessenberg
matrix the rotation k acts on rows k and k + 1 and makes entry (k + 1, k) zero; for the full matrix it works column
by column from the bottom up. It records the step at which each entry becomes zero, checks that every entry
below the diagonal becomes zero once and stays zero, that there are 5 and 14 steps, and that each rotation leaves
the earlier zeros zero."""

import numpy as np

from _qrl import cells
from mhb.figlib import FULL, figure


def rotate(A, i, j):
    """Rotate rows i - 1 and i of A to make A[i, j] zero."""
    a, b = A[i - 1, j], A[i, j]
    r = np.hypot(a, b)
    c, s = a / r, b / r
    A[[i - 1, i], :] = np.array([[c, s], [-s, c]]) @ A[[i - 1, i], :]
    A[i, j] = 0.0


def run(A, order):
    A = A.copy()
    step = {}
    for t, (i, j) in enumerate(order, start=1):
        rotate(A, i, j)
        step[(i, j)] = t
        for (p, q) in step:
            assert abs(A[p, q]) < 1e-14
    return A, step


rng = np.random.default_rng(6)
HESS = np.triu(rng.standard_normal((6, 6)), -1)
_, STEP_H = run(HESS, [(k + 1, k) for k in range(5)])
FULLM = rng.standard_normal((6, 4))
_, STEP_F = run(FULLM, [(i, j) for j in range(4) for i in range(5, j, -1)])
assert len(STEP_H) == 5 and len(STEP_F) == 14 == sum(6 - j - 1 for j in range(4))
assert set(STEP_F) == {(i, j) for j in range(4) for i in range(j + 1, 6)}

ALT = ("Two grids. (a) A 6 by 6 Hessenberg pattern: the cells on and above the diagonal are grey, the five cells "
       "just below the diagonal are accent and numbered 1 to 5 from the top left, and the cells further below are "
       "open. (b) A 6 by 4 grid: the cells on and above the diagonal are grey, and the 14 cells below are accent "
       "and numbered. In the first column the numbers run 1 to 5 from the bottom up, in the second 6 to 9, in the "
       "third 10 to 12, and in the fourth 13 and 14.")


def shade(step, i, j):
    if (i, j) in step:
        return ("accent", 0.55)
    return ("muted", 0.6) if j >= i or (step is STEP_H and i == j + 1) else None


@figure("c3-qrl-givens-order", size=(FULL, 2.0), panels=2, ratios=(6, 4), alt=ALT)
def order(a, b):
    for cv, step, cols, cap in ((a, STEP_H, 6, "Hessenberg"), (b, STEP_F, 4, "full")):
        cells(cv, 6, cols, lambda i, j, s=step: shade(s, i, j),
              values=lambda i, j, s=step: str(s[(i, j)]) if (i, j) in s else None)
        cv.caption = cap
