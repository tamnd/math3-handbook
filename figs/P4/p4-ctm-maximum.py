"""P4, Chapter 12, fig:ctm-maximum. The maximum of 20000 simulated paths, over the grid and with the bridge step.

The paths have 100 steps on [0, 1] and come from seed 5. The program checks both fractions above 1 against the exact
probability 0.3173: with the bridge step they agree within four standard errors, and over the grid the fraction is
too small by more than 0.02.
"""

import math

import numpy as np
from _ctm import bars, bridge_max, phi, tail

from mhb.figlib import FULL, figure

RUNS, N = 20000, 100
rng = np.random.default_rng(5)
B = np.hstack([np.zeros((RUNS, 1)), np.cumsum(rng.standard_normal((RUNS, N)) / math.sqrt(N), axis=1)])
GRID = B.max(axis=1)
FULLMAX = bridge_max(rng, B[:, :-1], B[:, 1:], 1 / N).max(axis=1)
P = tail(1)
assert abs(P - 0.3173) < 5e-5
assert abs((FULLMAX >= 1).mean() - P) < 4 * math.sqrt(P * (1 - P) / RUNS) and (GRID >= 1).mean() < P - 0.02

END, BIN = 3.2, 0.1
HIST = [np.histogram(d, bins=round(END / BIN), range=(0, END))[0] / RUNS / BIN for d in (GRID, FULLMAX)]
assert HIST[0][0] > 1.1 > 2 * phi(0.05) > 0.79 and abs(HIST[1][0] - 0.8) < 0.08

ALT = ("Two histograms from 0 to 3.2, each with the falling half of a bell curve. In panel a the first bar is much "
       "higher than the curve, and most of the other bars are a little lower than the curve. In panel b the bars "
       "follow the curve.")


@figure("p4-ctm-maximum", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def maximum(a, b):
    for c, hist, col in ((a, HIST[0], "series2"), (b, HIST[1], "series1")):
        c.axes(0, END, 0, 1.5, xlabel="m", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1], over=0.1)
        bars(c, 0, BIN, [float(v) for v in hist], col, 0.7)
        c.curve([(x / 20, 2 * phi(x / 20)) for x in range(65)], color="ink", width=0.9)
    a.caption = "grid times only"
    b.caption = "with the bridge step"
