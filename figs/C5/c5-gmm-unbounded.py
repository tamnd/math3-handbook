"""C5, Chapter 8, fig:gmm-unbounded. The log-likelihood of the 299 waits for the mixture 1/2 N(72.31, 13.87^2) + 1/2
N(80, s^2), whose first part is the normal distribution with the mean and the standard deviation (divisor n) of the
waits, against s from 10^-9 to 10^1.5 on a log scale. Thirteen waits equal 80, the first wait among them, so as s ->
0 the log-likelihood grows by 13 log 10 = 29.93 for each factor 10 by which s shrinks. The program checks the value
-1218.2914 at s = 10, the least value -1362.98 near s = 0.26 on the grid of step 10^-4 in log10 s over [-3, 1.5],
the local top -1211.38 near s = 5.9 on the same grid, the crossing of the level -1157.54 of the fitted mixture near
s = 3.3e-8 by bisection, and the value -1112.16 at s = 10^-9."""

import math

import numpy as np

from _gmm import Model, loglik, ml_cov, waits
from mhb.figlib import FULL, figure

W = waits()
MEAN, V = float(W.mean()), float(ml_cov(W)[0, 0])
assert round(MEAN, 2) == 72.31 and round(math.sqrt(V), 2) == 13.87
assert W[0, 0] == 80 and int((W[:, 0] == 80).sum()) == 13
FIT = -1157.5420                                   # the log-likelihood of the fit of fig:gmm-opening


def ell(s):
    return loglik(W, Model([0.5, 0.5], [[MEAN], [80]], [[[V]], [[s * s]]]))


assert round(ell(10), 4) == -1218.2914
assert abs(ell(1e-8) - ell(1e-7) - 13 * math.log(10)) < 1e-6 and round(13 * math.log(10), 2) == 29.93
GRID = np.arange(-3, 1.5 + 1e-9, 1e-4)
VALS = np.array([ell(10 ** e) for e in GRID])
LOW, ELOW = float(VALS.min()), float(GRID[VALS.argmin()])
assert round(LOW, 2) == -1362.98 and round(10 ** ELOW, 2) == 0.26
RIGHT = GRID > ELOW
TOP, ETOP = float(VALS[RIGHT].max()), float(GRID[RIGHT][VALS[RIGHT].argmax()])
assert round(TOP, 2) == -1211.38 and round(10 ** ETOP, 1) == 5.9 and ETOP < 1.5 - 0.01
a, b = -9.0, -7.0
for _ in range(60):
    c = (a + b) / 2
    a, b = (c, b) if ell(10 ** c) > FIT else (a, c)
CROSS = a
assert round(10 ** CROSS * 1e8, 1) == 3.3
assert round(ell(1e-9), 2) == -1112.16
ES = np.arange(-9, 1.5 + 1e-9, 0.02)
CURVE = [(e, ell(10 ** e)) for e in ES]
assert min(v for _, v in CURVE) > -1375 and max(v for _, v in CURVE) < -1105

ALT = ("A curve of the log-likelihood against the standard deviation s of the second part, on a log scale from 10 to"
       " the minus 9 up to about 30. From the right the curve rises to a top, about -1211, near s = 5.9, falls to "
       "its lowest value, about -1363, near s = 0.26, then rises along a straight line as s shrinks. A dashed level "
       "line at -1157.54 marks the fitted mixture; the curve passes above it near s = 3.3 times 10 to the minus 8 "
       "and keeps rising.")


@figure("c5-gmm-unbounded", size=(FULL, 2.2), aspect="auto", alt=ALT)
def unbounded(c):
    c.axes(-9, 1.5, -1380, -1075, xlabel="s", ylabel=r"\ell", xticks=[-8, -6, -4, -2, 0],
           xticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], yticks=[-1350, -1300, -1250, -1200, -1150],
           origin=(-9, -1380), zero="", over=0.4)
    c.segment((-9, FIT), (1.5, FIT), color="muted", width=0.6, dash="dashed")
    c.curve(CURVE)
    c.point((ELOW, LOW), color="accent", r=1.6)
    c.point((CROSS, FIT), color="ink", hollow=True, r=2.0)
