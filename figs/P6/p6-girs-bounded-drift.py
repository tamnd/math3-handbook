"""P6, Chapter 7, fig:girs-bounded-drift. The equation dX = -sgn(X) dt + dB of ex:girs-sgn-drift, with sgn(0) = -1.

The Euler scheme X_{k+1} = X_k - sgn(X_k) h + (B_{(k+1)h} - B_{kh}) with h = 0.01 from X_0 = 2, with the normals of
SplitMix64. (a) Five paths on [0, 8] (seed 761). (b) The histogram of X_8 over 5000 paths (seed 762), with bins of width
0.25 on [-3, 3] and scaled to area 1 over all values, against the density e^{-2|y|} (dashed). The program checks the
sample mean and variance against 0 and 1/2 within three standard errors.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _girs import bars, curve, normals, thin

STEPS, H = 800, 0.01
TIMES = np.linspace(0, STEPS * H, STEPS + 1)


def drift(x):
    return np.where(x > 0, -1.0, 1.0)


Z = normals(761, 5 * STEPS).reshape(5, STEPS) * math.sqrt(H)
X = np.empty((5, STEPS + 1))
X[:, 0] = 2.0
for k in range(STEPS):
    X[:, k + 1] = X[:, k] + drift(X[:, k]) * H + Z[:, k]

Z = normals(762, 5000 * STEPS).reshape(5000, STEPS) * math.sqrt(H)
Y = np.full(5000, 2.0)
for k in range(STEPS):
    Y = Y + drift(Y) * H + Z[:, k]
EDGES = np.linspace(-3, 3, 25)
COUNTS, _ = np.histogram(Y, bins=EDGES)
HEIGHTS = COUNTS / (5000 * 0.25)

assert abs(Y.mean()) < 3 * math.sqrt(0.5 / 5000) and abs(Y.var() - 0.5) < 3 * math.sqrt(1.25 / 5000)
assert -1.4 < X.min() and X.max() < 3.7 and HEIGHTS.max() < 0.8

ALT = ("Two panels. The first one shows five random paths that start at the height 2 at the time 0. Two of them first "
       "rise to about 3.5. All of them come down to 0 by about the time 4 and then wander around a dotted line at 0, "
       "between about -1.2 and 2, up to the time 8. The "
       "second one shows a histogram of bars over the interval from -3 to 3, highest near 0 at about 0.75 and falling "
       "off on both sides, with a dashed tent-shaped curve with a sharp peak at the height 1 at 0 that follows the "
       "tops of the bars.")


@figure("p6-girs-bounded-drift", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def bounded_drift(a, b):
    a.axes(0, 8, -1.5, 3.8, xlabel="t", ylabel="", xticks=[2, 4, 6, 8], yticks=[-1, 0, 1, 2, 3], over=0.25,
           origin=(0, -1.5), zero="")
    a.path([(0, 0), (8, 0)], color="muted", width=0.4, dash="dotted")
    for row in X:
        a.path(thin(TIMES, row, 250), color="series1", width=0.45, opacity=0.8)
    b.axes(-3, 3, 0, 1.05, xlabel="y", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.5, 1], over=0.1,
           origin=(-3, 0), zero="")
    bars(b, EDGES, HEIGHTS)
    b.path(curve(lambda y: math.exp(-2 * abs(y)), -3, 3, 600), color="ink", width=0.7, dash="dashed")
