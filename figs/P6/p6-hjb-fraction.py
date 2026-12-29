"""P6, Chapter 10, fig:hjb-fraction. The expected utility of a fixed fraction in the stock.

With r = 0.02, mu = 0.08, sigma = 0.2, the utility -1/y (gamma = 2) and X_0 = 1, eq:hjb-fixed-utility gives
E[-1/X_T] = -exp(-T (0.02 + 0.06 pi - 0.04 pi^2)), drawn for T = 1, 5 and 10 over pi in [-0.5, 2]. The program checks
that the largest value on a fine grid is at pi = 0.75 for every T, and the values at the maximum.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _hjb import curve


def utility(pi, t):
    return -math.exp(-t * (0.02 + 0.06 * pi - 0.04 * pi * pi))


GRID = np.linspace(-0.5, 2, 2501)
for T in (1, 5, 10):
    assert abs(GRID[int(np.argmax([utility(p, T) for p in GRID]))] - 0.75) < 1e-9
assert abs(utility(0.75, 1) + 0.9584) < 1e-4 and abs(utility(0.75, 10) + 0.6538) < 1e-4
assert abs(utility(-0.5, 10) + 1.2214) < 1e-4 and abs(utility(2, 1) + 1.0202) < 1e-4

ALT = ("Three curves over the fraction from -0.5 to 2, each shaped like an upside-down bowl with its top at the "
       "fraction 0.75, where a vertical line stands. The solid curve is nearly flat, between about -1.02 and -0.96. The dashed curve "
       "rises from about -1.1 to about -0.81 and falls back. The dotted curve rises from about -1.22 to about -0.65 "
       "and falls back.")


@figure("p6-hjb-fraction", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def fraction(c):
    c.axes(-0.5, 2, -1.25, -0.6, xlabel="\\pi", ylabel="", xticks=[0, 0.75, 1.5, 2], yticks=[-1.2, -1, -0.8],
           xticklabels=["0", "0.75", "1.5", "2"], over=0.06, origin=(-0.5, -1.25), zero="")
    c.path([(0.75, -1.25), (0.75, -0.6)], color="muted", width=0.4)
    for t, dash, color in ((1, "solid", "series1"), (5, "dashed", "series2"), (10, "dotted", "series3")):
        c.curve(curve(lambda p: utility(p, t), -0.5, 2), color=color, width=0.9, dash=dash)
