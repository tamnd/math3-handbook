"""P6, Chapter 10, fig:hjb-dpp. The cut of the dynamic programming principle.

The regulator of Section 10.5 with a = 0, b = q = r = 1, sigma = 0.5, T = 1, g_T = 0: p(s) = tanh(1 - s) and
v(s, y) = tanh(1 - s) y^2 + 0.25 log cosh(1 - s). (a) Five paths of dX = -tanh(1 - s) X ds + 0.5 dB from X_0 = 1 by
the Euler scheme with 500 steps, from SplitMix64 with the seed 1002; solid up to the cut s = 0.4 and thin after it.
(b) y -> v(0.4, y) on [-1.5, 1.5] with dots at the five states at the cut.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _hjb import curve, euler, increments, riccati

STEPS, T, CUT = 500, 1.0, 200
H = T / STEPS
TIMES = np.linspace(0, T, STEPS + 1)
DW = increments(1002, 5, STEPS, T)
X = [euler(1.0, lambda s, y: -math.tanh(1 - s) * y, row, H, 0.5) for row in DW]


def value(y):
    return math.tanh(0.6) * y * y + 0.25 * math.log(math.cosh(0.6))


_, P = riccati(0, 1, 1, 1, 0, 1.0, 1000)
assert np.abs(P - np.tanh(1 - np.linspace(0, 1, 1001))).max() < 1e-9
assert abs(value(0) - 0.04253) < 1e-5 and abs(math.tanh(0.6) - 0.53705) < 1e-5
CUTS = [float(x[CUT]) for x in X]
assert min(CUTS) > 0.54 and max(CUTS) < 1.11
assert min(x.min() for x in X) > -0.06 and max(x.max() for x in X) < 1.38

ALT = ("Two panels. The first one shows five ragged paths that start at the height 1 at the time 0 and run to the "
       "time 1, with a vertical line at the time 0.4. Up to the line the paths are solid, after it they are thin. At "
       "the line the paths are between about 0.54 and 1.1, and at the end between about 0 and 1.15. The second one "
       "shows an upward parabola over the state from -1.5 to 1.5, with its lowest value about 0.04 at 0, and five "
       "dots on its right branch at the states between about 0.54 and 1.1.")


@figure("p6-hjb-dpp", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def dpp(a, b):
    a.axes(0, 1, -0.2, 1.5, xlabel="s", ylabel="", xticks=[0.4, 1], yticks=[0.5, 1], over=0.08, origin=(0, 0),
           zero="0", halo=("x0.4",))
    a.path([(0.4, -0.2), (0.4, 1.5)], color="muted", width=0.4)
    for k, x in enumerate(X):
        color = f"series{k + 1}"
        a.curve([(float(t), float(y)) for t, y in zip(TIMES[:CUT + 1], x[:CUT + 1])], color=color, width=0.7)
        a.curve([(float(t), float(y)) for t, y in zip(TIMES[CUT:], x[CUT:])], color=color, width=0.3)
    b.axes(-1.5, 1.5, 0, 1.3, xlabel="y", ylabel="", xticks=[-1, 1], yticks=[0.5, 1], over=0.06, origin=(0, 0),
           zero="0")
    b.curve(curve(value, -1.5, 1.5), color="ink", width=0.9)
    for k, y in enumerate(CUTS):
        b.point((y, value(y)), color=f"series{k + 1}")
