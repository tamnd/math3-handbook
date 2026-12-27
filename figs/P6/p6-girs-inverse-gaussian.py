"""P6, Chapter 7, fig:girs-inverse-gaussian. The densities of the passage time T_1 of B_t + mu t at the level 1.

The density (2 pi t^3)^{-1/2} exp(-(1 - mu t)^2/(2t)) of eq:girs-inverse-gaussian on (0, 6] for mu = 0 (dotted),
mu = 0.5 (dashed) and mu = 1 (solid). The program checks by the trapezoid rule on (0, 400] that the densities for
mu = 0.5 and mu = 1 have the integral 1 and the means 2 and 1, and that for mu = 0 the integral over (0, 6] is
2 (1 - Phi(1/sqrt 6)).
"""

import numpy as np
from mhb.figlib import FULL, figure

from _girs import curve, ig_density, phibar

GRID = np.linspace(1e-4, 400, 4000001)


def moments(mu):
    f = np.array([ig_density(t, 1, mu) for t in GRID[:: 10]])
    t = GRID[:: 10]
    w = np.diff(t)
    return float(((f[:-1] + f[1:]) / 2 * w).sum()), float(((t[:-1] * f[:-1] + t[1:] * f[1:]) / 2 * w).sum())


for mu, mean in ((0.5, 2.0), (1.0, 1.0)):
    total, first = moments(mu)
    assert abs(total - 1) < 1e-4 and abs(first - mean) < 1e-3
SIX = np.linspace(1e-4, 6, 60001)
F0 = np.array([ig_density(t, 1, 0) for t in SIX])
assert abs(float(((F0[:-1] + F0[1:]) / 2).sum() * (SIX[1] - SIX[0])) - 2 * phibar(1 / 6 ** 0.5)) < 1e-4

ALT = ("Three curves over the time interval from 0 to 6, each starting at 0 at the time 0. A solid curve rises "
       "steeply to a peak of about 1.1 near the time one third and falls to almost 0 by the time 3. A dashed curve "
       "peaks lower, at about 0.6 near the time one half, and falls more slowly. A dotted curve peaks at about 0.48 "
       "near the time one third and has the heaviest tail, still clearly above 0 at the time 6.")


@figure("p6-girs-inverse-gaussian", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def inverse_gaussian(c):
    c.axes(0, 6, 0, 1.2, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1], over=0.2)
    for mu, dash, color in ((0.0, "dotted", "ink"), (0.5, "dashed", "series2"), (1.0, "solid", "series1")):
        c.curve([(0, 0)] + curve(lambda t: ig_density(t, 1, mu), 0.01, 6, 600), color=color, width=1.0, dash=dash)
