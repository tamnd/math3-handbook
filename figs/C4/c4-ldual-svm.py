"""C4, Chapter 4, fig:ldual-svm. The hyperplane of largest margin for 18 points in the plane.

The program solves the dual of the SVM with the pairwise updates of alg:ldual-svm-coordinate (svm in _c4dual.py, a copy
of SVM in examples/C4/dual) with a large box C, and checks the answer: w = (120, 50)/91 and beta = -449/91, so the
hyperplane is 120 a_1 + 50 a_2 = 449 and the strip has the width 2/|w| = 1.4. The support vectors are (1.9, 2.6),
(3.0, 3.6) and (4.0, 1.2). Each of them has the margin y_k(<w, a_k> + beta) = 1, every other point has a margin
larger than 1, and w = sum of lam_k y_k a_k with sum of lam_k y_k = 0."""

import math

from mhb.figlib import WIDE, figure

from _c4dual import svm

NEG = [(0.5, 1.0), (1.0, 2.2), (1.5, 0.6), (0.8, 3.0), (2.0, 1.5), (1.2, 1.4), (0.3, 2.4), (2.4, 0.5), (1.9, 2.6)]
POS = [(3.5, 2.8), (4.2, 1.8), (3.8, 3.8), (4.8, 3.0), (3.2, 4.4), (5.0, 2.0), (4.4, 4.6), (3.0, 3.6), (4.0, 1.2)]
A, Y = NEG + POS, [-1] * len(NEG) + [1] * len(POS)
LAM, W, BETA = svm(A, Y, 1e6)
assert abs(W[0] - 120 / 91) < 1e-9 and abs(W[1] - 50 / 91) < 1e-9 and abs(BETA + 449 / 91) < 1e-9
assert abs(2 / math.hypot(*W) - 1.4) < 1e-9
SV = [k for k in range(len(A)) if LAM[k] > 1e-9]
assert [A[k] for k in SV] == [(1.9, 2.6), (3.0, 3.6), (4.0, 1.2)]
assert [round(LAM[k], 3) for k in SV] == [1.020, 0.824, 0.196]
for k, (a, y) in enumerate(zip(A, Y)):
    m = y * (W[0] * a[0] + W[1] * a[1] + BETA)
    assert abs(m - 1) < 1e-9 if k in SV else m > 1 + 1e-3
assert abs(sum(LAM[k] * Y[k] for k in SV)) < 1e-9


def at(level, a2):
    """The point (a_1, a_2) with <w, a> + beta = level."""
    return ((level - BETA - W[1] * a2) / W[0], a2)


ALT = ("Eighteen points in the plane: nine hollow points at the lower left and nine filled points at the upper right. "
       "A solid line of negative slope separates them, with a dashed line on each side. One hollow point and two "
       "filled points lie on the dashed lines and are circled: the support vectors.")


@figure("c4-ldual-svm", size=(WIDE, 2.8), alt=ALT)
def svm_figure(c):
    c.view(-0.3, 5.6, -0.3, 5.0)
    c.axes(0, 5.3, 0, 4.7, xlabel="a_1", ylabel="a_2", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3, 4])
    for level, dash in ((0, "solid"), (-1, "dashed"), (1, "dashed")):
        c.segment(at(level, -0.1), at(level, 4.9), color="ink" if level == 0 else "muted", width=0.8, dash=dash)
    for k, (a, y) in enumerate(zip(A, Y)):
        c.point(a, hollow=y < 0, color="ink")
        if k in SV:
            c.circle(a, 0.15, color="accent", width=0.8)
