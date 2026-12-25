"""P6, Chapter 3, fig:itof-heat. A solution of the backward heat equation with a Brownian path on it.

(a) The level curves x^2 - t = c, that is x = +-(t + c)^{1/2} where t + c >= 0, for c = -1, -1/2, 0, 1/2, 1, 2, and a
path (t, B_t) on [0, 2] with 1000 steps from numpy's default generator with the seed 39. (b) The value B_t^2 - t along
the path. The program checks that the level curves solve the equation and that the path stays in the frame.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import paths, thin

T = np.linspace(0, 2, 1001)
B = paths(np.random.default_rng(39), 1, 1000, 2.0)[0]
F = B * B - T
LEVELS = [-1, -0.5, 0, 0.5, 1, 2]

assert np.abs(B).max() < 1.7 and -1.7 < F.min() and F.max() < 0.5
for x, t in [(0.3, 0.7), (-1.2, 1.5)]:
    e = 1e-5
    dt = ((x * x - (t + e)) - (x * x - (t - e))) / (2 * e)
    dxx = (((x + e) ** 2 - t) - 2 * (x * x - t) + ((x - e) ** 2 - t)) / (e * e)
    assert abs(dt + dxx / 2) < 1e-4


def level(c, sign):
    t0 = max(0.0, -c)
    return [(round(float(t), 4), round(sign * math.sqrt(t + c), 4)) for t in t0 + (2 - t0) * np.linspace(0, 1, 121) ** 2]


ALT = ("Two panels. The first one shows nested parabolas opening to the right in the plane of t and x, symmetric "
       "about the t axis, and a ragged path from the origin that rises to about 0.9, dips to about -0.2 near the "
       "time 1.4, then climbs to about 1.5 and ends near 1.3 at the time 2. The second one shows the value B "
       "squared minus t along the path, with a dashed line at 0: it starts at 0, stays mostly below 0, falls to "
       "about -1.6 near the time 1.6, jumps up to about 0.3 near the time 1.9 and ends near -0.2.")



@figure("p6-itof-heat", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def heat(a, b):
    a.axes(0, 2, -2, 2, xlabel="t", ylabel="x", xticks=[1, 2], yticks=[-2, -1, 1, 2], over=0.08, origin=(0, -2),
           zero="")
    a.path([(0, 0), (2, 0)], color="muted", width=0.3)
    for c in LEVELS:
        for sign in (1, -1):
            a.curve(level(c, sign), color="muted", width=0.5)
    a.curve(thin(T, B, 300), color="series1", width=0.6)
    b.axes(0, 2, -1.8, 0.6, xlabel="t", ylabel="B_t^2 - t", xticks=[1, 2], yticks=[-1.5, -1, -0.5, 0.5], over=0.08,
           origin=(0, -1.8), zero="")
    b.path([(0, 0), (2, 0)], color="muted", width=0.3, dash="dashed")
    b.curve(thin(T, F, 300), color="series1", width=0.6)
