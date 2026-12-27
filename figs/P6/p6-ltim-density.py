"""P6, Chapter 9, fig:ltim-density. The local times at t = 1 as the density of the occupation measure.

The path of ex:ltim-one-path (seed 2110, 2^16 steps on [0, 1], examples/P6/localtime). The solid curve is a -> L^a_1,
the sums of TanakaLocalTime at the levels a = 0.01 j. The steps are the histogram of the 2^16 grid values B_{k/n}
with bins of width 0.05, divided by n and by the width: the time spent in each bin per unit of level. The sums
0.01 sum_j L^a_1 = 0.9970 against the total time 1; the largest local time is 2.0199 at a = -0.15.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _ltim import STEPS, path, steps, tanaka

X = path(2110)
LEVELS = np.round(np.arange(-120, 61) * 0.01, 2)
PROFILE = np.array([tanaka(X, a)[-1] for a in LEVELS])
EDGES = np.round(np.arange(-24, 13) * 0.05, 2)
HIST = np.histogram(X[:-1], bins=EDGES)[0] / STEPS / 0.05

assert abs(PROFILE.max() - 2.0199) < 1e-4 and abs(LEVELS[PROFILE.argmax()] + 0.15) < 1e-9
assert abs(PROFILE.sum() * 0.01 - 0.9970) < 1e-4 and PROFILE[0] < 1e-12 and PROFILE[-1] < 1e-12
assert abs(HIST.max() - 1.774) < 1e-3 and abs(HIST.sum() * 0.05 - 1) < 1e-9

ALT = ("A ragged solid curve over the levels from -1.2 to 0.6, at 0 near both ends. Its highest peak, about 2, is "
       "near -0.15; two smaller peaks of about 1.1 lie near -0.9 and -0.8, one of about 0.95 near 0.3, and the curve "
       "is low near -0.6. A staircase outline of bars of width 0.05 follows the curve closely; its highest bar is "
       "near 1.8.")


@figure("p6-ltim-density", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def density(c):
    c.axes(-1.2, 0.6, 0, 2.2, xlabel="a", ylabel="", xticks=[-1, -0.5, 0.5], yticks=[1, 2], over=0.06,
           origin=(-1.2, 0), zero="")
    c.curve(steps(EDGES, HIST), color="series2", width=0.5)
    c.curve([(float(a), round(float(v), 4)) for a, v in zip(LEVELS, PROFILE)], color="series1", width=0.8)
