"""P6, Chapter 5, fig:ssde-flow. The flow of dX = sin X dt + (0.5 + 0.25 cos X) dB for thirteen starts.

The scheme of Euler and Maruyama with 5000 steps on [0, 5] for the starts -3, -2.5, ..., 3, all driven by the same
increments from numpy's default generator with the seed 53. The program checks that the order of the starts is kept
at every grid point, that the starts in (0, 3] end within 1 of pi and those in [-3, 0) within 1 of -pi.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import thin

STEPS, TMAX = 5000, 5.0
H = TMAX / STEPS
T = np.linspace(0, TMAX, STEPS + 1)
DB = math.sqrt(H) * np.random.default_rng(53).standard_normal(STEPS)
STARTS = np.arange(-3, 3.0001, 0.5)
X = np.empty((STEPS + 1, len(STARTS)))
X[0] = STARTS
for k in range(STEPS):
    x = X[k]
    X[k + 1] = x + np.sin(x) * H + (0.5 + 0.25 * np.cos(x)) * DB[k]

assert np.all(np.diff(X, axis=1) > 0)
END = X[-1]
assert np.all(np.abs(END[STARTS > 0] - math.pi) < 1) and np.all(np.abs(END[STARTS < 0] + math.pi) < 1)
assert -5 < X.min() and X.max() < 5

ALT = ("Thirteen ragged curves start at the evenly spaced points from -3 to 3 at the time 0. The curves from the "
       "positive starts climb and gather in a narrow bundle near the dashed level pi, those from the negative starts "
       "gather near the dashed level minus pi, and the curve from 0 rises slowly and joins the upper bundle. The "
       "curves come close but never cross.")

COLORS = ("series1", "series2", "series3", "series4", "series5")


@figure("p6-ssde-flow", size=(FULL, 2.4), aspect="auto", alt=ALT)
def flow(c):
    c.axes(0, 5, -5, 5, xlabel="t", ylabel="X^x_t", xticks=[1, 2, 3, 4, 5], yticks=[-3, 0, 3], over=0.08,
           origin=(0, -5), zero="")
    for y in (math.pi, -math.pi):
        c.path([(0, round(y, 4)), (5, round(y, 4))], color="muted", width=0.4, dash="dashed")
    for i in range(len(STARTS)):
        c.curve(thin(T, X[:, i], 250), color=COLORS[i % 5], width=0.5)
