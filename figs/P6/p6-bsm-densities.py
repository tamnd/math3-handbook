"""P6, Chapter 11, fig:bsm-densities. The law of S_1 under P and under Q.

The lognormal densities of S_1 = 100 exp((m - 0.02) + 0.2 Z) for m = 0.1 under P (solid) and m = 0.05 under Q
(dashed), on [50, 200], with the means 110.52 and 105.13 (vertical lines). The density under Q is the one under P
compressed toward 0 by the factor e^{-0.05}; the program checks this identity and the two peaks.
"""

import math

import numpy as np
from mhb.figlib import WIDE, figure

from _bsm import MU, R, SIGMA


def density(x, m):
    y = (np.log(x / 100) - (m - SIGMA ** 2 / 2)) / SIGMA
    return np.exp(-y * y / 2) / (x * SIGMA * math.sqrt(2 * math.pi))


X = np.linspace(50, 200, 1501)
FP, FQ = density(X, MU), density(X, R)
c = math.exp(-(MU - R))
assert np.allclose(FQ, density(X / c, MU) / c, rtol=1e-12)
assert abs(FP.max() - 0.01879) < 5e-5 and abs(FQ.max() - 0.01975) < 5e-5 and FQ.argmax() < FP.argmax()
assert abs(100 * math.exp(MU) - 110.52) < 5e-3 and abs(100 * math.exp(R) - 105.13) < 5e-3

ALT = ("A plot of two bell-shaped curves, skewed to the right, over the prices from 50 to 200. The solid curve peaks "
       "near 104 at a height of about 0.019; the dashed curve peaks near 99, a little higher. Two vertical lines "
       "mark the means, at about 110.5 for the solid curve and 105.1 for the dashed one.")


@figure("p6-bsm-densities", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def densities(p):
    p.axes(50, 206, 0, 0.022, xlabel="x", ylabel="", xticks=[50, 100, 150, 200], yticks=[0.01, 0.02],
           over=0.002, origin=(50, 0), zero="")
    for mean, color, dash in ((100 * math.exp(MU), "series1", "solid"), (100 * math.exp(R), "series2", "dashed")):
        p.path([(round(mean, 3), 0), (round(mean, 3), 0.021)], color=color, width=0.5, dash=dash)
    grid = np.linspace(50, 200, 301)
    for m, color, dash in ((MU, "series1", "solid"), (R, "series2", "dashed")):
        pts = [(round(float(x), 3), round(float(y), 7)) for x, y in zip(grid, density(grid, m))]
        p.curve(pts, color=color, width=1.0, dash=dash)
