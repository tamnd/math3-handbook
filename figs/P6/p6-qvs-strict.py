"""P6, Chapter 1, fig:qvs-strict. The mean 2 Phi(1/sqrt t) - 1 of 1/|B_t| for a Brownian motion in R^3 that starts
at the distance 1 from 0, for 0 <= t <= 10.

The two dots are the sample means of the Go package examples/P6/paths over 200000 draws with seed 7 (test TestStrict).
The program checks the closed form at t = 1 and t = 4 against the text, and that each sample mean is within three
standard errors of it.
"""

import math

from _qvs import phi_cdf

from mhb.figlib import FULL, figure


def mean(t):
    return 1.0 if t == 0 else 2 * phi_cdf(1 / math.sqrt(t)) - 1


SAMPLES = {1: (0.6823, 0.0012), 4: (0.3832, 0.0006)}
assert abs(mean(1) - 0.6827) < 5e-5 and abs(mean(4) - 0.3829) < 5e-5
assert all(abs(m - mean(t)) < 3 * se for t, (m, se) in SAMPLES.items())
assert abs(mean(10) - 0.2482) < 5e-4
TS = [k / 100 for k in range(1, 1001)]

ALT = ("A solid curve that starts at the height 1 at the time 0, stays near 1 for a short time, then falls, first fast "
       "and then slowly, to about 0.25 at the time 10. A dashed horizontal line stays at the height 1. Two dots lie on "
       "the curve at the times 1 and 4, at about 0.68 and 0.38.")


@figure("p6-qvs-strict", size=(FULL, 2.0), aspect="auto", alt=ALT)
def strict(c):
    c.axes(0, 10.3, 0, 1.15, xlabel="t", ylabel="", xticks=[1, 4, 10], yticks=[0.5, 1], over=0.3)
    c.path([(0, 1), (10.3, 1)], color="ink", width=0.8, dash="dashed")
    c.curve([(0.0, 1.0)] + [(t, round(mean(t), 5)) for t in TS], color="series1", width=1.2)
    for t, (m, _) in SAMPLES.items():
        c.point((t, m), color="series2", r=2.0)
