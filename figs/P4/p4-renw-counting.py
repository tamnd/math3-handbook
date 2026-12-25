"""P4, Chapter 7, fig:renw-counting. The ratio N_t / t for five lamps, with the band of two standard deviations.

The lifetimes are gamma with shape 2 and rate 1 (mean 2, variance 2), from numpy seed 5. By the central limit theorem
N_t has the variance near sigma^2 t / mu^3 = 0.25 t, so N_t / t has the standard deviation near sqrt(0.25 / t).
"""

import numpy as np
from _renw import lamps

from mhb.figlib import FULL, figure

T = 400
S = lamps(np.random.default_rng(5), 5, T)
TS = np.arange(5, T + 1)
R = [np.searchsorted(s, TS, side="right") / TS for s in S]
assert all(abs(r[-1] - 0.5) < 0.05 for r in R)

ALT = ("Five wiggly curves against the time from 5 to 400. They start between about 0.2 and 0.8 and come together near "
       "the level 0.5. Two dashed curves above and below the level 0.5 close in on it like a funnel, and the paths "
       "stay inside almost everywhere.")


@figure("p4-renw-counting", size=(FULL, 2.1), aspect="auto", alt=ALT)
def counting(c):
    c.axes(0, T, 0, 1, xlabel="t", ylabel=r"N_t / t", xticks=[100, 200, 300, 400], yticks=[0.25, 0.5, 0.75, 1],
           over=0.05, zero="0")
    c.path([(0, 0.5), (T, 0.5)], color="muted", width=0.5)
    for r, col in zip(R, ("series1", "series2", "series3", "series4", "series5")):
        c.curve([(float(t), float(y)) for t, y in zip(TS, r)], color=col, width=0.7)
    for sign in (-1, 1):
        t = np.geomspace(5, T, 120)
        c.path([(float(x), float(0.5 + sign * 2 * np.sqrt(0.25 / x))) for x in t], color="ink", width=0.7,
               dash="dashed")
