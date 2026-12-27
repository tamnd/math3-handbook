"""P6, Chapter 7, fig:girs-drift. Brownian motion with the drift -1/2 and the level 1.

(a) Twenty paths of B_t - t/2 on [0, 20] with 2000 steps each, from SplitMix64 with the seed 706 (the generator of
examples/P6/girsanov). The seven paths whose grid maximum reaches 1 are drawn in the first colour, the others in grey.
(b) The probability that B_s - s/2 reaches 1 by the time t, from exr:girs-max-drift, with its limit e^{-1} (dashed),
and the probability 2 (1 - Phi(1/sqrt t)) without drift (dotted). The program checks the values 0.1803 and 0.3667 of
Section 7.1 and the value 0.3173 at t = 1 without drift.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _girs import curve, max_drift, paths, phibar, thin

T, STEPS = 20.0, 2000
TIMES = np.linspace(0, T, STEPS + 1)
X = paths(706, 20, STEPS, T) - TIMES / 2
HIT = X.max(axis=1) >= 1

assert int(HIT.sum()) == 7 and -16.5 < X.min() and X.max() < 2.5
assert abs(max_drift(1, -0.5, 1) - 0.1803) < 5e-5 and abs(max_drift(1, -0.5, 20) - 0.3667) < 5e-5
assert abs(2 * phibar(1) - 0.3173) < 5e-5 and abs(max_drift(1, -0.5, 400) - math.exp(-1)) < 1e-6

ALT = ("Two panels. The first one shows twenty random paths that start at 0 at the time 0 and run to the time 20, with "
       "a horizontal line at the height 1. Seven coloured paths touch or cross the line, mostly early, and all paths "
       "drift down, ending between about -15 and -3. The second one shows a solid curve that rises from 0 and levels "
       "off just below a dashed line at about 0.37, and a dotted curve that rises faster and keeps climbing towards 1.")


@figure("p6-girs-drift", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def drift(a, b):
    a.axes(0, 20, -17, 3, xlabel="t", ylabel="", xticks=[5, 10, 15, 20], yticks=[-15, -10, -5, 1], over=0.6,
           origin=(0, -17), zero="")
    a.path([(0, 1), (20, 1)], color="ink", width=0.5, dash="dashed")
    for row, hit in zip(X, HIT):
        if not hit:
            a.path(thin(TIMES, row, 200), color="muted", width=0.35)
    for row, hit in zip(X, HIT):
        if hit:
            a.path(thin(TIMES, row, 200), color="series1", width=0.5)
    b.axes(0, 20, 0, 1, xlabel="t", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.37, 1], over=0.06,
           yticklabels=["0.37", "1"])
    b.path([(0, math.exp(-1)), (20, math.exp(-1))], color="ink", width=0.5, dash="dashed")
    b.curve([(0, 0)] + curve(lambda t: max_drift(1, -0.5, t), 0.02, 20, 400), color="series1", width=1.0)
    b.curve([(0, 0)] + curve(lambda t: 2 * phibar(1 / math.sqrt(t)), 0.02, 20, 400), color="series2", width=1.0,
            dash="dotted")
