"""P6, Chapter 5, fig:ssde-gbm. Paths of geometric Brownian motion with their mean and their median.

Twenty paths of S_t = 100 exp(0.03 t + 0.2 B_t) on [0, 10] with 1000 steps from numpy's default generator with the
seed 51, the mean 100 e^{0.05 t} and the median 100 e^{0.03 t} of ex:ssde-stock. The program checks the values 164.87
and 134.99 at t = 10 and that about half of the paths end below the median.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import curve, paths, thin

MU, SIGMA, S0, TMAX = 0.05, 0.2, 100.0, 10.0
T = np.linspace(0, TMAX, 1001)
P = S0 * np.exp((MU - SIGMA ** 2 / 2) * T + SIGMA * paths(np.random.default_rng(51), 20, 1000, TMAX))

assert round(S0 * math.exp(MU * TMAX), 2) == 164.87 and round(S0 * math.exp(0.03 * TMAX), 2) == 134.99
BELOW = int((P[:, -1] < S0 * math.exp(0.03 * TMAX)).sum())
assert 6 <= BELOW <= 14
assert 30 < P.min() and P.max() < 380

ALT = ("Twenty ragged paths start together at 100 and fan out over the time 0 to 10; by the end they range from "
       "about LOW to about HIGH. A solid curve, the mean, rises smoothly to about 165, and a dashed curve, the "
       "median, rises more slowly to about 135. BELOW of the paths end below the dashed curve.")
ALT = ALT.replace("LOW", str(int(round(float(P[:, -1].min()), -1)))).replace(
    "HIGH", str(int(round(float(P[:, -1].max()), -1)))).replace("BELOW", str(BELOW))

COLORS = ("series1", "series2", "series3", "series4", "series5")


@figure("p6-ssde-gbm", size=(FULL, 2.3), aspect="auto", alt=ALT)
def gbm(c):
    c.axes(0, 10, 0, 380, xlabel="t", ylabel="S_t", xticks=[2, 4, 6, 8, 10], yticks=[100, 200, 300], over=0.15)
    for i, p in enumerate(P):
        c.curve(thin(T, p, 200), color=COLORS[i % 5], width=0.35)
    c.curve(curve(lambda t: S0 * math.exp(MU * t), 0, 10), color="ink", width=1.1)
    c.path(curve(lambda t: S0 * math.exp(0.03 * t), 0, 10), color="ink", width=1.1, dash="dashed")
