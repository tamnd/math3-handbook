"""C5, Chapter 5, fig:clf-knn. The k-NN regions for k = 1, 5 and 25 on simulated data (seed 20260504): 100 points of
class 0 normal with mean (0, 0) and covariance I, and 100 of class 1 normal with mean (1.5, 1.5) and covariance I.
The shaded part of each panel is the part the rule calls class 1, on a grid of 96 by 96 cells; the dashed line is the
Bayes boundary x_1 + x_2 = 1.5. On 2000 new points (seed 20260604) the test errors are 407, 326 and 304, and the
training errors are 0, 21 and 24. The Bayes error is Phi(-1.5 / sqrt 2) = 0.1444. The program checks these
numbers."""

import math

import numpy as np

from _clf import KNN_CHOLS, KNN_MEANS, KNN_SEED, KNN_TEST_SEED, errors, gaussians, knn, mark
from mhb.figlib import FULL, figure, tint

X, Y = gaussians(KNN_SEED, KNN_MEANS, KNN_CHOLS, [100, 100])
Q, YQ = gaussians(KNN_TEST_SEED, KNN_MEANS, KNN_CHOLS, [1000, 1000])
KS = [1, 5, 25]
assert [errors(knn(X, Y, 2, X, k)[0], Y) for k in KS] == [0, 21, 24]
assert [errors(knn(X, Y, 2, Q, k)[0], YQ) for k in KS] == [407, 326, 304]
assert round(0.5 * math.erfc(1.5 / math.sqrt(2) / math.sqrt(2)), 4) == 0.1444
X0, X1, N = -3.2, 4.7, 96
assert X.min() > X0 and X.max() < X1
H = (X1 - X0) / N
CEN = X0 + H * (np.arange(N) + 0.5)
GRID = np.array([(x, y) for y in CEN for x in CEN])
REG = {k: knn(X, Y, 2, GRID, k)[0].reshape(N, N) for k in KS}

ALT = ("Three square panels of the same 200 points, filled dots in the lower left and hollow dots in the upper "
       "right. In each, a shaded area marks where the rule says class 1, and a dashed diagonal line marks the Bayes "
       "boundary. For k = 1 the shaded area has a ragged edge with islands around single points. For k = 5 the edge "
       "is smoother, and for k = 25 it lies close to the dashed line.")


@figure("c5-clf-knn", size=(FULL, 2.0), panels=3, aspect="equal", alt=ALT)
def knn_regions(*cs):
    for c, k in zip(cs, KS):
        c.view(X0, X1, X0, X1)
        R = REG[k]
        for r in range(N):
            row, j = R[r], 0
            while j < N:
                if row[j] == 1:
                    e = j
                    while e < N and row[e] == 1:
                        e += 1
                    y0, y1 = X0 + r * H, X0 + (r + 1.3) * H
                    c.path([(X0 + j * H, y0), (X0 + e * H, y0), (X0 + e * H, y1), (X0 + j * H, y1)], color=None,
                           closed=True, fill=tint("series2", 0.75), layer=0)
                    j = e
                else:
                    j += 1
        c.path([(X0, X0), (X1, X0), (X1, X1), (X0, X1)], color="muted", width=0.4, closed=True)
        c.line((0, 1.5), (1.5, 0), color="ink", width=0.7, dash="dashed")
        for x, y in zip(X, Y):
            mark(c, x, y, r=0.8)
        c.label(((X0 + X1) / 2, X1), f"k = {k}", pos="above", size="footnotesize")
