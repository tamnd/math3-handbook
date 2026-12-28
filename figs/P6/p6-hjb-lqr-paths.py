"""P6, Chapter 10, fig:hjb-lqr-paths. Paths with and without the feedback -0.618 x.

dX = u dt + 0.5 dB from X_0 = 2 on [0, 5] by the Euler scheme with 500 steps, for three Brownian paths from
SplitMix64 with the seed 1003. Each is drawn under u = 0 (thin) and under u = -p X with p = (sqrt 5 - 1)/2 (thick),
with the same increments and the same colour.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _hjb import euler, increments

STEPS, T = 500, 5.0
H = T / STEPS
GOLD = (math.sqrt(5) - 1) / 2
TIMES = np.linspace(0, T, STEPS + 1)
DW = increments(1003, 3, STEPS, T)
FREE = [euler(2.0, lambda s, x: 0.0, row, H, 0.5) for row in DW]
FED = [euler(2.0, lambda s, x: -GOLD * x, row, H, 0.5) for row in DW]

assert min(x.min() for x in FREE) > -0.4 and max(x.max() for x in FREE) < 2.46
assert min(x.min() for x in FED) > -0.97 and max(x.max() for x in FED) < 2.1
assert max(abs(x[-1]) for x in FED) < 0.76 and max(abs(x[STEPS // 2:]).max() for x in FED) < 1.2

ALT = ("Six ragged curves over the time from 0 to 5, all starting at the height 2, in three colours with one thin "
       "and one thick curve of each colour. The thin curves wander between about -0.4 and 2.45. The thick curves "
       "fall towards 0 during about two units of time and then move between about -1 and 1.")


@figure("p6-hjb-lqr-paths", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def lqr_paths(c):
    c.axes(0, 5, -1.2, 2.6, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[-1, 1, 2], over=0.3,
           origin=(0, 0), zero="0")
    for k, color in enumerate(("series1", "series2", "series3")):
        c.curve([(float(t), float(x)) for t, x in zip(TIMES[::2], FREE[k][::2])], color=color, width=0.35)
        c.curve([(float(t), float(x)) for t, x in zip(TIMES[::2], FED[k][::2])], color=color, width=1.0)
