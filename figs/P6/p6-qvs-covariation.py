"""P6, Chapter 1, fig:qvs-covariation. Two Brownian paths B^1 and W = 0.6 B^1 + 0.8 B^2 on [0, 1], and the sums of
the products of their increments along 1000 equal pieces.

The paths have 1000 steps and the generator has seed 5. The sum at s = 1 has the mean 0.6 and the standard deviation
sqrt((1 + 0.6^2)/1000) = 0.037; the program checks that it is within four standard deviations of 0.6, and that the
sample correlation of the increments is within 0.1 of 0.6. In panel (a) the time axis is drawn at the bottom, so that
the paths, their labels and the tick labels do not meet.
"""

import math

import numpy as np
from _qvs import walk

from mhb.figlib import FULL, figure

N, RHO = 1000, 0.6
H = 1 / N
rng = np.random.default_rng(5)
B1, B2 = walk(rng, N, H), walk(rng, N, H)
W = RHO * B1 + math.sqrt(1 - RHO ** 2) * B2
T = H * np.arange(N + 1)
C = np.concatenate([[0.0], np.cumsum(np.diff(B1) * np.diff(W))])
assert abs(C[-1] - RHO) < 4 * math.sqrt((1 + RHO ** 2) / N)
assert abs(np.corrcoef(np.diff(B1), np.diff(W))[0, 1] - RHO) < 0.1
YP = (float(min(B1.min(), W.min())) - 0.1, float(max(B1.max(), W.max())) + 0.1)
YC = (min(0.0, float(C.min())) - 0.02, max(float(C.max()), RHO) + 0.08)


def pts(y, step=2):
    return [(float(t), round(float(v), 4)) for t, v in zip(T[::step], y[::step])]


ALT = ("Two panels with the time from 0 to 1. Left: two ragged paths, one solid and one dashed, that start at 0 and "
       "move up and down mostly together. Right: a ragged rising solid curve, the sum of the products of the "
       "increments, which stays close to a dashed straight line from 0 to 0.6.")


@figure("p6-qvs-covariation", size=(FULL, 2.1), panels=2, aspect="auto", share=False, alt=ALT)
def covariation(a, b):
    a.axes(0, 1.05, *YP, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0], over=0.05, zero="", halo=True,
           origin=(0.0, YP[0]))
    a.curve(pts(B1), color="series1", width=0.6)
    a.curve(pts(W), color="series2", width=0.6, dash="dashed")
    a.label((1.0, float(B1[-1])), "B^1", pos="right")
    a.label((1.0, float(W[-1])), "W", pos="right")
    b.axes(0, 1.05, *YC, xlabel="s", ylabel="", xticks=[0.5, 1], yticks=[0.3, 0.6], over=0.05, zero="")
    b.path([(0, 0), (1, RHO)], color="ink", width=0.8, dash="dashed")
    b.curve(pts(C), color="series1", width=0.8)
