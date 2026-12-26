"""P6, Chapter 3, fig:itof-exponential. Paths of E(B)_t = e^{B_t - t/2}, their mean and their median.

(a) Eight paths on [0, 4] with 2000 steps from numpy's default generator with the seed 9. (b) The sample mean of
E(B)_t over 4000 paths with 400 steps from the seed 9 again (a fresh generator), and the median e^{-t/2}. The program
checks that exactly one of the eight paths climbs above 3, the median 0.1353 at t = 4, and that the sample mean stays
within three standard errors (e^t - 1)^{1/2}/4000^{1/2} of 1.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import curve, paths, thin

T = np.linspace(0, 4, 2001)
P = np.exp(paths(np.random.default_rng(9), 8, 2000, 4.0) - T / 2)
TM = np.linspace(0, 4, 401)
MEAN = np.exp(paths(np.random.default_rng(9), 4000, 400, 4.0) - TM / 2).mean(axis=0)
SE = np.sqrt(np.expm1(TM) / 4000)

assert int((P.max(axis=1) > 3).sum()) == 1 and P.max() < 3.5
assert int((P[:, -1] < 0.3).sum()) >= 5
assert round(math.exp(-2), 4) == 0.1353 and round(float(SE[-1]), 3) == 0.116
assert np.all(np.abs(MEAN - 1) <= 2 * SE) and round(float(MEAN[-1]), 2) == 0.87
assert np.all(np.abs(MEAN - 1) <= 3 * SE + 1e-12) and 0.8 < MEAN.min() and MEAN.max() < 1.1

ALT = ("Two panels. The first one shows eight positive ragged paths that start at 1, with a dashed line at the "
       "level 1. Most of them sink toward 0 by the time 4; one climbs just above 3 near the time 0.5 and comes "
       "down again, and another rises again to about 1.9 shortly before the end. The second one shows a slightly "
       "ragged sample mean that stays between about 0.87 and 1.03, close to the level 1, and ends near 0.87, and "
       "a dashed curve, the median, that falls smoothly from 1 to about 0.14.")


COLORS = ("series1", "series2", "series3", "series4", "series5", "series1", "series2", "series3")


@figure("p6-itof-exponential", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def exponential(a, b):
    a.axes(0, 4, 0, 3.5, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 3], over=0.12)
    a.path([(0, 1), (4, 1)], color="muted", width=0.3, dash="dashed")
    for p, color in zip(P, COLORS):
        a.curve(thin(T, p, 250), color=color, width=0.45)
    b.axes(0, 4, 0, 1.2, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], over=0.12)
    b.curve(thin(TM, MEAN, 200), color="series1", width=0.7)
    b.path(curve(lambda t: math.exp(-t / 2), 0, 4), color="ink", width=0.7, dash="dashed")
