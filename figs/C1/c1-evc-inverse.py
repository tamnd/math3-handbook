"""C1, Chapter 9, fig:evc-inverse. The rate of inverse iteration against the shift. For a matrix with the
eigenvalues 1, 2 and 4, inverse iteration with the shift sigma converges to the eigenvector of the eigenvalue nearest
to sigma, with the rate |lambda_j - sigma| / |lambda_k - sigma|, where lambda_k is the second nearest. The program
draws this rate for sigma in [0, 5]. It checks it at sigma = 0.3, 1.8, 2.6 and 4.5 by running inverse iteration on
Q diag(1, 2, 4) Q^T (Q orthogonal, numpy seed 11) from x_0 = (1, 1, 1): the tangent of the angle to the target
eigenvector falls by the predicted factor per step, to within 1 percent, over steps 6 to 12."""

import math

import numpy as np

from _evc import inverse
from mhb.figlib import WIDE, figure

LAM = [1.0, 2.0, 4.0]


def rate(s):
    d = sorted(abs(l - s) for l in LAM)
    return d[0] / d[1]


Q, _ = np.linalg.qr(np.random.default_rng(11).standard_normal((3, 3)))
A = Q @ np.diag(LAM) @ Q.T
CHECK = {}
for s in (0.3, 1.8, 2.6, 4.5):
    j = min(range(3), key=lambda i: abs(LAM[i] - s))
    xs = inverse(A, s, np.ones(3), 12)
    tans = [np.linalg.norm(x - (x @ Q[:, j]) * Q[:, j]) / abs(x @ Q[:, j]) for x in xs]
    CHECK[s] = (tans[12] / tans[6]) ** (1 / 6)
    assert abs(CHECK[s] / rate(s) - 1) < 0.01, (s, CHECK[s], rate(s))

ALT = ("A plot of the convergence rate of inverse iteration, from 0 to 1, against the shift sigma from 0 to 5. The "
       "curve touches 0 at the eigenvalues 1, 2 and 4, which are marked on the axis, and rises to 1 at the "
       "midpoints 1.5 and 3, where two eigenvalues are equally near. Beyond 4 it rises again toward 1. Four points "
       "on the curve, at sigma = 0.3, 1.8, 2.6 and 4.5, are rates measured from runs of inverse iteration.")


@figure("c1-evc-inverse", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 5.2, 0, 1.1, xlabel="\\sigma", ylabel="\\text{rate}", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[0.5, 1], xticklabels=["0", "1", "2", "3", "4", "5"], yticklabels=["0.5", "1"], grid=True,
           over=0.1)
    c.function(rate, 0, 5, n=801, color="ink", width=1.0)
    for l in LAM:
        c.point((l, 0), r=1.6, color="accent")
    for s, r in CHECK.items():
        c.point((s, r), r=1.6, color="accent", hollow=True)
