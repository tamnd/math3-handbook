"""P4, Chapter 9, fig:gpr-posterior. The conditional law in the example with five observations, numpy seed 3.

K(s, t) = exp(-(s - t)^2 / 2), the noise has the standard deviation 0.1. The figure shows the mean, the band of 1.96
standard deviations and three simulated paths of the conditional law. The program checks the numbers of the text.
"""

import math

import numpy as np

from _gpr import band, factor, posterior, pts
from mhb.figlib import FULL, figure

TIMES, Y = np.array([0.5, 1.2, 2.5, 3.2, 4.0]), np.array([0.6, 1.1, 0.2, -0.7, -0.5])


def k(s, t):
    return math.exp(-(s - t) ** 2 / 2)


M, C = posterior(k, TIMES, Y, 0.01, [1.2, 1.85, 2.5, 6.0])
assert [f"{m:.2f} {math.sqrt(v):.2f}" for m, v in zip(M, np.diag(C))] == ["1.09 0.10", "1.00 0.17", "0.18 0.10",
                                                                           "0.08 0.98"]
S = np.linspace(-1, 7, 161)
MEAN, COV = posterior(k, TIMES, Y, 0.01, S)
SD = np.sqrt(np.diag(COV))
PATHS = [MEAN + factor(COV, 1e-9) @ z for z in np.random.default_rng(3).standard_normal((3, len(S)))]
assert max(np.abs(p).max() for p in PATHS) < 3

ALT = ("Five data points, a smooth curve near them and a shaded band around the curve. The band is thin between the first "
       "and the last point and opens to nearly -2 and 2 on both sides. Three thin smooth curves stay close "
       "together between these points and part on both sides.")


@figure("p4-gpr-posterior", size=(FULL, 2.4), aspect="auto", alt=ALT)
def toy(c):
    c.axes(-1, 7.15, -2.7, 2.7, xlabel="t", ylabel="", xticks=[-1, 0, 1, 2, 3, 4, 5, 6, 7],
           yticks=[-2, -1, 0, 1, 2], over=0.1, origin=(-1, -2.7), zero="")
    c.region(band(S, MEAN - 1.96 * SD, MEAN + 1.96 * SD), color="muted", k=0.8)
    for p in PATHS:
        c.curve(pts(S, p), color="muted", width=0.5)
    c.curve(pts(S, MEAN), color="accent", width=1.2)
    c.points(pts(TIMES, Y), r=1.8)
