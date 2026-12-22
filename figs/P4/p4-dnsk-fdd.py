"""P4, Chapter 13, fig:dnsk-fdd. The pair of the values at 1/2 and 1 of 1000 walks with exponential steps.

Seed 8, first n = 4 and then n = 400. The ellipses {z : z' C^{-1} z = -2 log(1 - p)} have the probabilities p = 1/2
and 9/10 for the normal law with the covariance matrix C of (B_{1/2}, B_1).
"""

import math

import numpy as np
from _dnsk import expo, rescaled

from mhb.figlib import FULL, figure

rng = np.random.default_rng(8)
DATA = []
for n in (4, 400):
    w = rescaled(expo(rng, (1000, n)))
    DATA.append(w[:, [n // 2, n]])
assert DATA[0][:, 0].min() >= -1 and DATA[0][:, 1].min() >= -2
ROOT = np.linalg.cholesky(np.array([[0.5, 0.5], [0.5, 1.0]]))
INV = np.linalg.inv(ROOT)
for p in (0.5, 0.9):
    f = float(((DATA[1] @ INV.T) ** 2).sum(axis=1).__le__(-2 * math.log(1 - p)).mean())
    assert abs(f - p) < 4 * math.sqrt(p * (1 - p) / 1000)
X, Y = (-2.4, 4.2), (-3.7, 4.7)
OUT = [int(((d[:, 0] > X[1]) | (d[:, 0] < X[0]) | (d[:, 1] > Y[1]) | (d[:, 1] < Y[0])).sum()) for d in DATA]
assert OUT == [0, 0]

ALT = ("Two clouds of small points with two ellipses each, whose long axis rises to the right. In panel a the cloud "
       "has a sharp corner at the lower left and a straight left edge, and it spreads to the upper right beyond the "
       "ellipses. In panel b the cloud has the form of the ellipses.")


@figure("p4-dnsk-fdd", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def draw(a, b):
    for c, d, n in ((a, DATA[0], 4), (b, DATA[1], 400)):
        c.axes(*X, *Y, xlabel=r"\widetilde{W}_n(\frac12)", ylabel=r"\widetilde{W}_n(1)", xticks=[-2, 2],
               yticks=[-2, 2, 4], over=0.1, zero="", halo=True)
        for x, y in d:
            c.point((round(float(x), 2), round(float(y), 2)), color="series1", r=0.45)
        for p in (0.5, 0.9):
            r = math.sqrt(-2 * math.log(1 - p))
            c.path([tuple(round(float(v), 3) for v in r * ROOT @ [math.cos(s), math.sin(s)])
                    for s in (2 * math.pi * k / 90 for k in range(91))], color="series2", width=0.9)
        c.caption = f"n = {n}"
