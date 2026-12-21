"""C5, Chapter 11, fig:krn-svm. The soft-margin SVM with the linear kernel and C = 1 on 40 simulated points: 20 around
(0, 0) with label -1 and 20 around (2.5, 2.5) with label +1, standard deviation 1 (seed 20261226). SMO with the pair
of the largest violation gives w = (1.1726, 0.8966) and beta = -2.9080, a strip of width 2/|w| = 1.355, and 8
support vectors: 3 on the edges of the strip and 5 with lambda = C, of which 4 lie inside the strip and 1 on the
wrong side. One filled point that is not a support vector lies a little outside the strip, with margin 1.216. The program
checks these numbers."""

import numpy as np

from _kmc import mark
from _krn import blob_data, smo
from mhb.figlib import FULL, figure

X, Y = blob_data()
C = 1.0
LAM, BETA, _ = smo(X @ X.T, Y, C, tol=1e-10)
W = (LAM * Y) @ X
M = Y * (X @ W + BETA)
assert [round(v, 4) for v in W] == [1.1726, 0.8966] and round(BETA, 4) == -2.908
assert round(2 / np.linalg.norm(W), 3) == 1.355
SV = LAM > 0
assert SV.sum() == 8 and (LAM >= C).sum() == 5
assert (abs(M[SV & (LAM < C)] - 1) < 1e-6).all() and (SV & (LAM < C)).sum() == 3
assert ((M < 1 - 1e-6) & (M >= 0)).sum() == 4 and (M < 0).sum() == 1 and Y[M < 0][0] == 1
assert (M[~SV] > 1 - 1e-9).all()
assert ((M > 1 + 1e-6) & (M < 1.25)).sum() == 1 and round(M[(M > 1 + 1e-6) & (M < 1.25)][0], 3) == 1.216
BOX = (-2.5, 5.0, -3.5, 4.6)
assert X[:, 0].min() > BOX[0] and X[:, 0].max() < BOX[1] and X[:, 1].min() > BOX[2] and X[:, 1].max() < BOX[3]

ALT = ("About 40 points in two overlapping clouds, filled dots up and to the right and hollow dots down and to the "
       "left. A solid line runs from upper left to lower right between them, with a dashed line on each side "
       "bounding a strip. Eight points are circled: three on the dashed lines, four inside the strip and one "
       "filled dot beyond the solid line on the side of the hollow dots.")


def line(level):
    """The segment of w . x + beta = level inside the box."""
    x0, x1, y0, y1 = BOX
    pts = []
    for x in (x0, x1):
        y = (level - BETA - W[0] * x) / W[1]
        if y0 <= y <= y1:
            pts.append((x, y))
    for y in (y0, y1):
        x = (level - BETA - W[1] * y) / W[0]
        if x0 <= x <= x1:
            pts.append((x, y))
    return pts[:2]


@figure("c5-krn-svm", size=(FULL, 2.8), alt=ALT)
def svm(c):
    c.view(*BOX)
    p, q = line(0.0)
    c.segment(p, q, color="ink", width=0.9)
    for level in (-1.0, 1.0):
        p, q = line(level)
        c.segment(p, q, color="muted", width=0.6, dash="dashed")
    for x, y in zip(X, Y):
        mark(c, x, 0 if y > 0 else 1, r=1.2)
    for x in X[SV]:
        c.circle(tuple(x), 0.2, color="ink", width=0.5)
    c.path([BOX[:3:2], (BOX[1], BOX[2]), BOX[1::2], (BOX[0], BOX[3])], color="light", width=0.4, closed=True)
