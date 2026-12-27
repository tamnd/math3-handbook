"""P6, Chapter 7, fig:girs-density-process. The density process Z_t = e^{B_t - t/2} of ex:girs-density-drift.

(a) Twenty paths of Z on [0, 4] with 400 steps each, from SplitMix64 with the seed 731, drawn as log Z = B_t - t/2 with
the ticks labelled by Z, and the median e^{-t/2} (dashed). (b) Over 2000 other paths (seed 732): the sample mean of Z_t
(solid) against the mean 1 (dashed), and the share of paths with Z_t < 1 (dotted), whose exact value is
Phi(sqrt(t)/2), 0.8413 at t = 4. The program checks the share against it within three standard errors.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _girs import Phi, paths, thin

T, STEPS = 4.0, 400
TIMES = np.linspace(0, T, STEPS + 1)
LOGZ = paths(731, 20, STEPS, T) - TIMES / 2
MANY = np.exp(paths(732, 2000, STEPS, T) - TIMES / 2)
MEAN = MANY.mean(axis=0)
SHARE = (MANY < 1).mean(axis=0)

assert -6.2 < LOGZ.min() and LOGZ.max() < 2.9
assert abs(SHARE[-1] - Phi(1)) < 3 * math.sqrt(Phi(1) * (1 - Phi(1)) / 2000) and abs(SHARE[-1] - 0.84) < 0.005
assert 0.85 < MEAN.min() and MEAN.max() < 1.1

ALT = ("Two panels. The first one shows twenty random paths on the time interval from 0 to 4 on a logarithmic scale "
       "with the marks 0.01, 0.1, 1 and 10, all starting at 1. They spread out, one rising above 10 and many falling "
       "below 0.1, and a dashed straight line falls through their middle. The second one shows a solid curve that "
       "wanders near a dashed line at the height 1, ending a little below it at about 0.88, and a dotted curve that "
       "starts near 0.5 just after the time 0 and rises slowly to about 0.84 at the time 4.")


@figure("p6-girs-density-process", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def density_process(a, b):
    marks = [math.log(0.01), math.log(0.1), 0.0, math.log(10)]
    a.axes(0, 4, -6.3, 3, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=marks,
           yticklabels=["0.01", "0.1", "1", "10"], over=0.15, origin=(0, -6.3), zero="")
    for row in LOGZ:
        a.path(thin(TIMES, row, 200), color="series1", width=0.4, opacity=0.7)
    a.path([(0, 0), (4, -2)], color="ink", width=0.7, dash="dashed")
    b.axes(0, 4, 0, 1.2, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 0.84, 1], over=0.15)
    b.path([(0, 1), (4, 1)], color="ink", width=0.5, dash="dashed")
    b.curve([(round(float(t), 3), round(float(m), 4)) for t, m in zip(TIMES, MEAN)], color="series1", width=0.9)
    b.curve([(round(float(t), 3), round(float(s), 4)) for t, s in zip(TIMES[1:], SHARE[1:])], color="series2",
            width=0.9, dash="dotted")
