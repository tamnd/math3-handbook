"""C5, Chapter 1, fig:dmx-whitening. The 221 eruptions of Old Faithful with a measured duration before whitening, in
minutes (left), and after whitening by the Cholesky factor of the sample covariance (right). The curve on the left is
the ellipse of Mahalanobis distance 2 around the mean (72.16, 3.488); on the right it becomes the circle of radius 2.
The program checks the mean, the Cholesky factor L with entries 14.543, -0.838 and 0.887, and that the whitened data
have the identity as sample covariance to 1e-12."""

import math

import numpy as np

from _dmx import cov, geyser, whiten
from mhb.figlib import HALF, figure

X = geyser()
M = X.mean(0)
L = np.linalg.cholesky(cov(X))
W = whiten(X)
assert np.allclose(M, [72.158, 3.4877], atol=5e-4)
assert np.allclose([L[0, 0], L[1, 0], L[1, 1]], [14.5433, -0.8382, 0.8869], atol=5e-4)
assert np.allclose(cov(W), np.eye(2), atol=1e-12)
T = np.linspace(0, 2 * math.pi, 160)
CIRCLE = 2 * np.stack([np.cos(T), np.sin(T)], axis=1)

ALT = ("Two scatter plots. Left, the eruptions with wait from 43 to 108 minutes across and duration from 0.8 to 5.5 "
       "minutes up: short waits come with long durations, and a tilted ellipse surrounds most points. Right, the "
       "whitened points spread equally in all directions about the origin, in two groups, and most of them lie "
       "inside a circle of radius 2.")


@figure("c5-dmx-whitening", size=(2 * HALF, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def whitening(a, b):
    a.axes(40, 112, 0.5, 6.0, xlabel=r"\text{wait}", ylabel=r"\text{duration}", xticks=[50, 70, 90, 110],
           yticks=[1, 2, 3, 4, 5], origin=(40, 0.5), zero="", over=2)
    for x in X:
        a.point(tuple(x), color="muted", r=0.9)
    a.path([tuple(M + L @ u) for u in CIRCLE], color="accent", width=1.1)
    a.point(tuple(M), color="accent", r=1.6)
    a.caption = "before, in minutes"
    b.aspect = "equal"
    b.axes(-3, 3, -3, 3, xlabel=r"w_1", ylabel=r"w_2", xticks=[-2, 0, 2], yticks=[-2, 0, 2],
           origin=(-3, -3), zero="", over=0.2)
    for w in W:
        b.point(tuple(w), color="muted", r=0.9)
    b.path([tuple(u) for u in CIRCLE], color="accent", width=1.1)
    b.caption = "after whitening"
