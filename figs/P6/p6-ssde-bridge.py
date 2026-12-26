"""P6, Chapter 5, fig:ssde-bridge. Solutions of dX = -X/(1 - t) dt + dB from 0 on [0, 1].

Eight paths with 1000 steps of length h, each drawn from the exact transition of the equation: given X_t, the value
X_{t + h} is normal with the mean X_t (1 - t - h)/(1 - t) and the variance h (1 - t - h)/(1 - t), by eq:ssde-bridge.
The normals come from numpy's default generator with the seed 57. The last step has the variance 0 and ends at 0.
The band is plus and minus 2 (t (1 - t))^{1/2}. The program checks that the transition variances add up to t (1 - t)
along the grid and that every path ends at 0.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import curve, thin

STEPS = 1000
H = 1 / STEPS
T = np.linspace(0, 1, STEPS + 1)
Z = np.random.default_rng(57).standard_normal((8, STEPS))
P = np.zeros((8, STEPS + 1))
VAR = [0.0]
for k in range(STEPS):
    t = k * H
    r = max(1 - t - H, 0.0) / (1 - t)
    P[:, k + 1] = r * P[:, k] + math.sqrt(H * r) * Z[:, k]
    VAR.append(r * r * VAR[-1] + H * r)

assert all(abs(VAR[k] - T[k] * (1 - T[k])) < 1e-9 for k in range(0, STEPS + 1, 50))
assert np.all(P[:, -1] == 0) and np.abs(P).max() < 1.6

ALT = ("Eight ragged paths start at 0 at the time 0, spread out to values between about -1 and 1 near the middle, "
       "and are pulled back to 0 at the time 1. Two dashed arcs, symmetric about 0, reach the heights plus and "
       "minus 1 at the time one half and close at both ends; the paths stay mostly inside them.")

COLORS = ("series1", "series2", "series3", "series4", "series5")


@figure("p6-ssde-bridge", size=(FULL, 2.2), aspect="auto", alt=ALT)
def bridge(c):
    c.axes(0, 1, -1.6, 1.6, xlabel="t", ylabel="X_t", xticks=[0.25, 0.5, 0.75, 1], yticks=[-1, 0, 1], over=0.03,
           origin=(0, -1.6), zero="")
    c.path([(0, 0), (1, 0)], color="muted", width=0.3)
    for i, p in enumerate(P):
        c.curve(thin(T, p, 250), color=COLORS[i % 5], width=0.45)
    for s in (1, -1):
        c.path(curve(lambda t: s * 2 * math.sqrt(max(t * (1 - t), 0.0)), 0, 1, 300), color="ink", width=0.8,
               dash="dashed")
