"""C5, Chapter 5, fig:clf-lda-qda. Two simulated classes (seed 20260502) of 100 points each: class 0 normal with mean
(0, 0) and covariance I, class 1 normal with mean (2, 1) and covariance L L^T with L = [[1.6, 0], [1.2, 0.6]]. The
straight line is the LDA boundary and the curve the QDA boundary, both fitted to the 200 points. LDA misplaces 38 of
them and QDA 31; on 2000 new points (seed 20260602) the errors are 420 and 360. The program checks these numbers."""

import numpy as np

from _clf import (CONIC_CHOLS, CONIC_MEANS, CONIC_SEED, CONIC_TEST_SEED, Gaussian, chain, contour, errors,
                  gaussians, mark)
from mhb.figlib import WIDE, figure

X, Y = gaussians(CONIC_SEED, CONIC_MEANS, CONIC_CHOLS, [100, 100])
Q, YQ = gaussians(CONIC_TEST_SEED, CONIC_MEANS, CONIC_CHOLS, [1000, 1000])
LDA, QDA = Gaussian(X, Y, 2, True), Gaussian(X, Y, 2, False)
assert (errors(LDA.predict(X), Y), errors(QDA.predict(X), Y)) == (38, 31)
assert (errors(LDA.predict(Q), YQ), errors(QDA.predict(Q), YQ)) == (420, 360)
X0, X1, Y0, Y1 = -3, 7, -3, 5.5
assert X[:, 0].min() > X0 and X[:, 0].max() < X1 and X[:, 1].min() > Y0 and X[:, 1].max() < Y1


def diff(g):
    return lambda P: (lambda s: s[:, 1] - s[:, 0])(g.scores(P))


LINES = {name: [l for l in chain(contour(diff(g), X0, X1, Y0, Y1, 120)) if len(l) > 3]
         for name, g in (("LDA", LDA), ("QDA", QDA))}
assert len(LINES["LDA"]) == 1

ALT = ("A scatter plot of 200 points: filled dots of class 0 in a round cloud around the origin and hollow dots of "
       "class 1 in a long cloud tilted up to the right around (2, 1). A straight line runs between the clouds. A "
       "dashed curve has two branches: one opens to the upper right around most of the long cloud, and the other is "
       "at the lower left, around its lower end.")


@figure("c5-clf-lda-qda", size=(WIDE, 2.9), aspect="equal", alt=ALT)
def lda_qda(c):
    c.view(X0, X1, Y0, Y1)
    c.axes(X0, X1 - 0.3, Y0, Y1 - 0.3, xlabel="x_1", ylabel="x_2", xticks=[-2, 2, 4, 6], yticks=[-2, 2, 4],
           over=0.3, bare=("0",), halo=("y-2",))
    for x, y in zip(X, Y):
        mark(c, x, y, r=1.0)
    for l in LINES["LDA"]:
        c.path(l, color="ink", width=0.9)
    for l in LINES["QDA"]:
        c.path(l, color="ink", width=0.9, dash="dashed")
    c.text((0.35, 4.6), "LDA", pos="right", size="footnotesize", halo=True)
    c.text((2.45, 4.6), "QDA", pos="left", size="footnotesize", halo=True)
