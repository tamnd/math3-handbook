"""P6, Chapter 10, fig:hjb-controlled. One controlled equation under two controls.

dX = u dt + 0.5 dB from X_0 = 1 on [0, 2] by the Euler scheme with 400 steps, for three Brownian paths from
SplitMix64 with the seed 1001 (the generator of examples/P6/control). Each path is drawn under the constant control
u = 0.5 (solid) and under the Markov control alpha(s, x) = -x (dashed), with the same increments and the same colour.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _hjb import euler, increments

STEPS, T = 400, 2.0
H = T / STEPS
TIMES = np.linspace(0, T, STEPS + 1)
DW = increments(1001, 3, STEPS, T)
UP = [euler(1.0, lambda s, x: 0.5, row, H, 0.5) for row in DW]
BACK = [euler(1.0, lambda s, x: -x, row, H, 0.5) for row in DW]

assert min(u.min() for u in UP) > 0.5 and max(u.max() for u in UP) < 2.9
assert min(b.min() for b in BACK) > -0.26 and max(b.max() for b in BACK) < 1.11
assert min(u[-1] for u in UP) > 1.6 and max(abs(b[-1]) for b in BACK) < 0.74

ALT = ("Six ragged curves over the time from 0 to 2, all starting at the height 1, in three colours with one solid "
       "and one dashed curve of each colour. The solid curves climb and end between about 1.6 and 2.9. The dashed "
       "curves fall towards 0 and move between about -0.25 and 1.1, ending between about -0.1 and 0.73.")


@figure("p6-hjb-controlled", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def controlled(c):
    c.axes(0, 2, -0.5, 3, xlabel="t", ylabel="", xticks=[0.5, 1, 1.5, 2], yticks=[1, 2, 3], over=0.15,
           origin=(0, 0), zero="0")
    for k, color in enumerate(("series1", "series2", "series3")):
        c.curve([(float(t), float(x)) for t, x in zip(TIMES[::2], UP[k][::2])], color=color, width=0.6)
        c.curve([(float(t), float(x)) for t, x in zip(TIMES[::2], BACK[k][::2])], color=color, width=0.6,
                dash="dashed")
