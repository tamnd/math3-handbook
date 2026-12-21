"""C5, Chapter 5, fig:clf-separation. Left: two simulated classes (seed 20260503) of 20 points each, normal with
covariance 0.25 I and means (0, 0) and (2, 2). The line x_1 + x_2 = 2 separates them: x_1 + x_2 - 2 is at most -0.46
on class 0 and at least 0.93 on class 1. Right: the log-likelihood l(t b) of the logistic model along b = (-2, 1, 1),
which rises from -40 log 2 = -27.73 at t = 0 towards 0; it is -6.40, -1.86, -0.31 and -0.028 at t = 1, 2, 4, 8. The
program checks these numbers."""

import numpy as np

from _clf import SEP_CHOLS, SEP_MEANS, SEP_SEED, design, gaussians, loglik, mark
from mhb.figlib import FULL, figure

X, Y = gaussians(SEP_SEED, SEP_MEANS, SEP_CHOLS, [20, 20])
M = X.sum(1) - 2
assert round(M[Y == 0].max(), 2) == -0.46 and round(M[Y == 1].min(), 2) == 0.93
D, B = design(X), np.array([-2.0, 1.0, 1.0])


def ell(t):
    return loglik(D, Y, t * B)[0]


assert [round(ell(t), r) for t, r in ((0, 2), (1, 2), (2, 2), (4, 2), (8, 3))] == [-27.73, -6.40, -1.86, -0.31,
                                                                                     -0.028]
TS = np.linspace(0, 8, 161)
LS = np.array([ell(t) for t in TS])
assert np.all(np.diff(LS) > 0) and LS[-1] < 0
assert X.min() > -1.1 and X.max() < 3.5

ALT = ("Two panels. Left: 20 filled dots around the origin and 20 hollow dots around (2, 2), with a straight line "
       "between them that no point crosses. Right: a curve of the log-likelihood against t from 0 to 8, rising "
       "steeply from -27.73 and flattening below 0.")


@figure("c5-clf-separation", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def separation(a, b):
    a.view(-1.3, 3.8, -1.3, 3.8)
    a.axes(-1.3, 3.5, -1.3, 3.5, xlabel="x_1", ylabel="x_2", xticks=[-1, 1, 2, 3], yticks=[-1, 1, 2, 3], over=0.2,
           halo=("0", "y1"))
    a.line((-1, 3), (3, -1), color="ink", width=0.8)
    for x, y in zip(X, Y):
        mark(a, x, y, r=1.1)
    a.label((3.3, -1.2), r"x_1 + x_2 = 2", pos="above left", size="footnotesize", halo=True)
    b.axes(0, 8.4, -29, 0, xlabel="t", ylabel=r"\ell(t b)", xticks=[2, 4, 6, 8], yticks=[-25, -20, -15, -10, -5],
           origin=(0, 0), over=0.4, zero="0", halo=("x2", "x4"))
    b.curve(list(zip(TS, LS)), color="ink")
    b.point((0, ell(0)), color="ink", r=1.4)
    b.label((0, ell(0)), r"-27.73", pos="right", size="footnotesize")
