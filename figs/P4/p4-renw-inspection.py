"""P4, Chapter 7, fig:renw-inspection. The lives of new bulbs, and of the bulbs that burn at the time 50.

The lifetimes are gamma with shape 2 and rate 1, 20000 of each kind from numpy seed 5. The program checks the means 2
and 3 within 0.04.
"""

import math

import numpy as np
from _renw import bars, lamps

from mhb.figlib import FULL, figure

RUNS, T = 20000, 50.0
rng = np.random.default_rng(5)
NEW = rng.gamma(2.0, size=RUNS)
S = np.hstack([np.zeros((RUNS, 1)), lamps(rng, RUNS, T)])
K = (S <= T).sum(axis=1)
ROWS = np.arange(RUNS)
FOUND = S[ROWS, K] - S[ROWS, K - 1]
assert abs(NEW.mean() - 2) < 0.04 and abs(FOUND.mean() - 3) < 0.04

ALT = ("Two histograms on the range from 0 to 10, each with a smooth curve that fits it. In panel a the peak is at 1 "
       "and a dashed line marks the mean 2. In panel b the peak is lower and at 2, small lives are rare, and a dashed "
       "line marks the mean 3.")
END, BIN = 10, 0.25


@figure("p4-renw-inspection", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def inspection(a, b):
    for c, data, f, mean, col in ((a, NEW, lambda x: x * math.exp(-x), 2, "series1"),
                                  (b, FOUND, lambda x: x * x * math.exp(-x) / 2, 3, "series2")):
        c.axes(0, END, 0, 0.4, xlabel="x", ylabel="", xticks=[2, 3, 6, 9], yticks=[0.2, 0.4], over=0.02)
        h, _ = np.histogram(data, bins=int(END / BIN), range=(0, END))
        bars(c, 0, BIN, [float(v) for v in h / RUNS / BIN], col, 0.7)
        c.curve([(x / 20, f(x / 20)) for x in range(20 * END + 1)], color="ink", width=0.9)
        c.path([(mean, 0), (mean, 0.4)], color="ink", width=0.7, dash="dashed")
    a.caption = "new bulbs"
    b.caption = r"bulbs found at the time $50$"
