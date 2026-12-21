"""C5, Chapter 11, fig:krn-svm-rings. The soft-margin SVM with the Gaussian kernel of width 1 and C = 10 on the 300
simulated rings (seed 20261223). The solid curve is the boundary f = 0 and the dashed curves are f = 1 and f = -1;
the 23 support vectors are circled, none with lambda = C. The curve f = 1 runs through the inner ring and f = -1
has a closed part inside the outer ring and parts outside it, where f returns towards beta = -0.586. The boundary makes no error on a second draw of 300
points (seed 20261224), while the linear kernel with the same C makes 104. The program checks these numbers and
that each level set is one closed curve around the inner ring."""

import numpy as np

from _kmc import mark
from _krn import RING_TEST_SEED, chain, contour, gauss, ring_data, smo
from mhb.figlib import FULL, figure

X, Y = ring_data()
XT, YT = ring_data(RING_TEST_SEED)
C, S = 10.0, 1.0
LAM, BETA, _ = smo(gauss(X, X, S), Y, C)
SV = LAM > 0
assert SV.sum() == 23 and (LAM >= C).sum() == 0
assert round(BETA, 3) == -0.586
assert (np.sign(gauss(XT, X, S) @ (LAM * Y) + BETA) != YT).sum() == 0
LL, LB, _ = smo(X @ X.T, Y, C, maxit=10 ** 6)
assert (np.sign(XT @ X.T @ (LL * Y) + LB) != YT).sum() == 104


def f(P):
    return gauss(P, X, S) @ (LAM * Y) + BETA


LEVELS = {level: chain(contour(f, -3.5, 3.5, -3.5, 3.5, 120, level)) for level in (0.0, 1.0, -1.0)}
RAD = {level: [np.hypot(*np.array(line).T) for line in lines] for level, lines in LEVELS.items()}
assert len(LEVELS[0.0]) == 1 and len(LEVELS[1.0]) == 1      # f = 0 and f = 1 are closed curves
assert RAD[1.0][0].max() < 1.33 < 1.74 < RAD[0.0][0].min() and RAD[0.0][0].max() < 2.0
INNER = [k for k, r in enumerate(RAD[-1.0]) if r.max() < 3.0]
assert len(INNER) == 1 and RAD[-1.0][INNER[0]].min() > 2.0  # f = -1: one closed curve inside the outer ring
assert all(r.min() > 3.3 for k, r in enumerate(RAD[-1.0]) if k != INNER[0])   # and pieces outside it

ALT = ("Two circles of points, a filled inner ring and a hollow outer ring. A solid closed curve between them, at a distance "
       "between 1.75 and 2 from the centre, is the boundary. A dashed closed curve runs along the outer edge of the "
       "inner ring. Another dashed closed curve hugs the outer ring from inside, and dashed arcs run outside the "
       "outer ring near the frame. A few points on each ring, on the side facing the "
       "other ring, are circled.")


@figure("c5-krn-svm-rings", size=(FULL, 2.9), alt=ALT)
def svm_rings(c):
    c.view(-3.5, 3.5, -3.5, 3.5)
    c.path(LEVELS[0.0][0], color="ink", width=0.9)
    for level in (1.0, -1.0):
        for line in LEVELS[level]:
            c.path(line, color="muted", width=0.6, dash="dashed")
    for x, y in zip(X, Y):
        mark(c, x, 0 if y > 0 else 1, r=1.0)
    for x in X[SV]:
        c.circle(tuple(x), 0.16, color="ink", width=0.5)
