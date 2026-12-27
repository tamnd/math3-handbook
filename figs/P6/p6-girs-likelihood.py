"""P6, Chapter 7, fig:girs-likelihood. The likelihood of a drift from one path.

(a) One path of X_t = 0.5 t + B_t on [0, 10] with 1000 steps, from SplitMix64 with the seed 772. (b) Its log-likelihood
theta X_10 - 5 theta^2 of eq:girs-likelihood for -0.5 <= theta <= 1.5, with the maximum at X_10/10 (dot) and the true
drift 0.5 (dashed). The program checks that the maximum is within two standard deviations 1/sqrt 10 of 0.5.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _girs import curve, paths, thin

T, STEPS = 10.0, 1000
TIMES = np.linspace(0, T, STEPS + 1)
X = paths(772, 1, STEPS, T)[0] + 0.5 * TIMES
HAT = float(X[-1] / T)


def loglik(theta):
    return theta * X[-1] - T * theta * theta / 2


assert abs(HAT - 0.5) < 2 / math.sqrt(T) and abs(HAT - 0.4521) < 5e-5 and -0.4 < X.min() and X.max() < 5.9

ALT = ("Two panels. The first one shows one random path from 0 on the time interval from 0 to 10 that dips slightly "
       "below 0 at first and then climbs with wiggles to about 5.7 near the time 9.7, ending at about 4.5. The second "
       "one shows a downward parabola in theta from -0.5 to 1.5, with its highest point, marked by a dot, at about "
       "0.45 and the height 1, just left of a dashed vertical line at 0.5.")


@figure("p6-girs-likelihood", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def likelihood(a, b):
    a.axes(0, 10, -0.5, 6, xlabel="t", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[0, 2, 4], over=0.5,
           origin=(0, -0.5), zero="")
    a.path(thin(TIMES, X, 300), color="series1", width=0.6)
    top = loglik(HAT)
    b.axes(-0.5, 1.5, -5.5, 1.6, xlabel=r"\theta", ylabel="", xticks=[0, 0.5, 1, 1.5], yticks=[-4, -2, 0],
           over=0.1, origin=(-0.5, -5.5), zero="")
    b.path([(0.5, -5.5), (0.5, 1.6)], color="ink", width=0.5, dash="dashed")
    b.curve(curve(loglik, -0.5, 1.5, 200), color="series1", width=1.0)
    b.point((round(HAT, 4), round(top, 4)), color="series2", r=1.8)
