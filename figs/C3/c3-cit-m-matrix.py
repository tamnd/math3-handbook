"""C3, Chapter 9, fig:cit-m-matrix. The 5-point matrix A of the 3 by 3 grid, n = 9, and its inverse.

Left: the sign pattern of A, with the positive diagonal and the negative entries off the diagonal. Right: A^-1 as
a heat map. The program checks that every entry of A^-1 is positive, that the smallest is 3/224 = 0.013 and the
largest 3/8, at the centre, and that 224 A^-1 has integer entries."""

import numpy as np

from _cit import five_point
from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

A = five_point(3)
B = np.linalg.inv(A)
assert (B > 0).all()
assert abs(B.min() - 3 / 224) < 1e-12 and abs(B.max() - 3 / 8) < 1e-12 and abs(B[4, 4] - 3 / 8) < 1e-12
assert np.allclose(224 * B, np.round(224 * B), atol=1e-9)
assert round(B.min(), 3) == 0.013
assert A.shape == (9, 9) and (np.diag(A) == 4).all() and np.count_nonzero(A < 0) == 24 and (A[A < 0] == -1).all()

ALT = ("Two 9 by 9 grids of squares. Left: the matrix A, with 4 on the diagonal in accent, -1 in grey squares for "
       "the 24 pairs of neighbours, and white squares for the zeros. Right: the inverse of A, every square shaded, "
       "dark on the diagonal and darkest at the centre entry 3/8, light far from the diagonal, the lightest 3/224.")


def grid9(c, col):
    for i in range(9):
        for j in range(9):
            x, y = j, 8 - i
            sq = [(x, y), (x + 0.92, y), (x + 0.92, y + 0.92), (x, y + 0.92)]
            k = col(i, j)
            if k is None:
                c.path(sq, color="light", width=0.4, closed=True)
            else:
                c.path(sq, color=None, closed=True, fill=k)


@figure("c3-cit-m-matrix", size=(WIDE, 2.2), panels=2, alt=ALT)
def mmatrix(a, b):
    grid9(a, lambda i, j: "accent" if i == j else ("muted" if A[i, j] < 0 else None))
    a.label((4.5, 9.3), r"\operatorname{sign} A", pos="above", size="footnotesize")
    grid9(b, lambda i, j: tint("accent", 1 - (B[i, j] / B.max()) ** 0.5))
    b.label((4.5, 9.3), r"A^{-1} > 0", pos="above", size="footnotesize")
