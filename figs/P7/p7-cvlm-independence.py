"""P7, Chapter 12, fig:cvlm-independence. The scaled median of 100 normal data against the scaled mean, for 400 samples.

The program checks with 20000 samples that the covariance of the median and the mean is near 1 and that the rest is not
correlated with the mean, with the variance near pi/2 - 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 100


def draw(rng, reps):
    x = rng.standard_normal((reps, N))
    return math.sqrt(N) * x.mean(axis=1), math.sqrt(N) * np.median(x, axis=1)


delta, s = draw(np.random.default_rng(1), 20000)
rest = s - delta
assert abs(np.mean(s * delta) - 1) < 0.03 and abs(np.mean(rest * delta)) < 0.02 and abs(np.mean(rest**2) - (math.pi / 2 - 1)) < 0.04
DELTA, S = draw(np.random.default_rng(12), 400)
assert max(np.abs(DELTA).max(), np.abs(S).max()) < 4.4

ALT = ("Two clouds of 400 points. (a) The points lie along a rising straight line through 0 and scatter around it by about 0.75 to each "
       "side. (b) The points form a flat cloud around the horizontal axis with the same scatter for every value of Delta.")


@figure("p7-cvlm-independence", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def independence(a, b):
    for c, y, name in ((a, S, "S_n"), (b, S - DELTA, "S_n - \\Delta_n")):
        c.axes(-3.6, 3.6, -4.4, 4.4, xlabel="\\Delta_n", ylabel=name, xticks=[-2, 2], yticks=[-4, -2, 2, 4], over=0.0, zero="",
               halo=("x-2", "x2", "y-4", "y-2", "y2", "y4"))
        c.scatter([(float(u), float(v)) for u, v in zip(DELTA, y)], color="accent", r=0.6)
    a.segment((-3.4, -3.4), (3.4, 3.4), color="ink", width=0.9)
    a.caption = "the error"
    b.caption = "the rest"
