"""P6, Chapter 10, fig:hjb-merton-wealth. Wealth under three constant fractions.

For a constant fraction pi the wealth of eq:hjb-merton-wealth from X_0 = 1 is
X_t = exp((r + pi (mu - r) - pi^2 sigma^2 / 2) t + pi sigma B_t) by prop:ssde-gbm, with r = 0.02, mu = 0.08,
sigma = 0.2. One Brownian path on [0, 10] with 1000 steps, from SplitMix64 with the seed 1004, drives the three
fractions 0.25 (solid), 0.75 (dashed) and 1.5 (dotted). The thin curves are the medians exp(G t) with
G = r + pi (mu - r) - pi^2 sigma^2 / 2.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _hjb import increments

STEPS, T = 1000, 10.0
TIMES = np.linspace(0, T, STEPS + 1)
B = np.concatenate([[0.0], np.cumsum(increments(1004, 1, STEPS, T)[0])])
FRACTIONS = (0.25, 0.75, 1.5)


def rate(pi):
    return 0.02 + pi * 0.06 - pi * pi * 0.02


WEALTH = {pi: np.exp(rate(pi) * TIMES + pi * 0.2 * B) for pi in FRACTIONS}
assert abs(math.exp(10 * rate(0.75)) - 1.7117) < 1e-4 and abs(math.exp(10 * rate(1.5)) - 1.9155) < 1e-4
assert abs(WEALTH[0.25][-1] - 1.4949) < 1e-4 and abs(WEALTH[0.75][-1] - 2.0776) < 1e-4
assert abs(WEALTH[1.5][-1] - 2.8220) < 1e-4 and abs(WEALTH[1.5].max() - 5.2528) < 1e-4
assert WEALTH[1.5].min() > 0.7 and all(np.ptp(WEALTH[1.5]) > np.ptp(WEALTH[p]) for p in (0.25, 0.75))

ALT = ("Three ragged curves over the time from 0 to 10 years, all starting at the wealth 1, with three thin smooth "
       "curves that rise slowly from 1 to between about 1.4 and 1.9. The solid ragged curve stays between about 0.97 "
       "and 1.58. The dashed one moves between about 0.87 and 2.7. The dotted one swings most, from about 0.71 up to "
       "about 5.25, and ends near 2.8.")


@figure("p6-hjb-merton-wealth", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def merton_wealth(c):
    c.axes(0, 10, 0, 5.5, xlabel="t", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[1, 2, 3, 4, 5], over=0.2,
           zero="0")
    for pi, dash, color in zip(FRACTIONS, ("solid", "dashed", "dotted"), ("series1", "series2", "series3")):
        c.curve([(float(t), math.exp(rate(pi) * t)) for t in TIMES[::50]], color=color, width=0.35)
        c.curve([(float(t), float(x)) for t, x in zip(TIMES[::2], WEALTH[pi][::2])], color=color, width=0.7,
                dash=dash)
