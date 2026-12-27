"""P6, Chapter 9, fig:ltim-ray-knight. The local times at the hitting time of 1, by the walks of RayKnight.

Each walk steps up or down by one from 0, stays at 0 instead of stepping down from 0, and stops at n; v_j is the
number of visits to j divided by n, the estimate of L^a_{T_1} at a = j/n (examples/P6/localtime). (a) One profile
j/n -> v_j (solid) for n = 100 and the seed 97; the means of v_j over the 20000 walks with n = 50 and the seed 96 at
every fifth level (dots); the mean 2(1 - a) of the theorem of Ray and Knight (dashed). (b) The histogram of v_0 over
the same 20000 walks, bins of width 0.5, against the exponential density e^{-x/2}/2 of mean 2 (dashed). The means at
a = 0, 0.2, 0.5, 0.8 are those of the table of Section 9.8, and the sample variance of v_0 is 3.7987.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _ltim import curve, ray_knight, steps

ONE = ray_knight(97, 100, 1)[0]
V = ray_knight(96, 50, 20000)
MEANS = V.mean(axis=0)
EDGES = np.round(np.arange(0, 21) * 0.5, 2)
HIST = np.histogram(V[:, 0], bins=EDGES)[0] / len(V) / 0.5

assert np.allclose(MEANS[[0, 10, 25, 40]], [1.9750, 1.5751, 0.9945, 0.3962], atol=1e-4)
assert abs(V[:, 0].var() - 3.7987) < 1e-4 and ONE[-1] == 0 and MEANS[-1] == 0
assert abs(ONE[0] - 2.44) < 1e-9 and abs(ONE.max() - 2.55) < 1e-9 and ONE[:-1].min() > 0
assert 0.4 < HIST[0] < 0.5 and abs((V[:, 0] > 8).mean() - 0.016) < 1e-3

ALT = ("Two panels. The first one shows a ragged solid curve over the levels from 0 to 1, starting near 2.4, "
       "peaking at about 2.55 just after 0, falling to about 1 near the level 0.2, staying below 1 from about 0.35, "
       "wandering between about 0.3 and 0.7 and staying close to 0 from about 0.85 to the level 1. Dots at every "
       "0.1 lie on a dashed straight line from 2 at the level 0 down to 0 at the level 1. The second one shows a "
       "staircase outline of bars of width 0.5 over [0, 10], highest near 0.44 at the left and decreasing, close "
       "to a dashed decreasing exponential curve that starts at 0.5.")


@figure("p6-ltim-ray-knight", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def ray_knight_profiles(a, b):
    a.axes(0, 1, 0, 2.8, xlabel="a", ylabel="", xticks=[0.5, 1], yticks=[1, 2], over=0.06, zero="0")
    a.curve([(0, 2), (1, 0)], color="series2", width=0.6, dash="dashed")
    a.curve([(j / 100, round(float(v), 4)) for j, v in enumerate(ONE)], color="series1", width=0.6)
    a.scatter([(j / 50, round(float(MEANS[j]), 4)) for j in range(0, 51, 5)], color="series2", r=1.6)
    b.axes(0, 10, 0, 0.55, xlabel="x", ylabel="", xticks=[2, 4, 6, 8], yticks=[0.25, 0.5], over=0.06, zero="0")
    b.curve(steps(EDGES, HIST), color="series1", width=0.6)
    b.curve(curve(lambda x: np.exp(-x / 2) / 2, 0, 10), color="series2", width=0.7, dash="dashed")
