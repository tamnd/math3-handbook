"""P3, Chapter 6, fig:chf-circle. The values exp(i t X) of a sample on the unit circle, and their mean.

The sample is 200 exponential values with the mean 1 from numpy's default generator with the seed 2. For t = 0.5, 1
and 3 the panels draw the 200 points exp(i t x_j) on the unit circle, their mean (a large dot), and the exact value
1 / (1 - i t) of the characteristic function (a hollow dot). The mean lies inside the disc, since an average of
points of the circle lies in its convex hull. The program checks that the mean is within 0.1 of the exact value.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X = np.random.default_rng(2).exponential(1.0, 200)
TS = (0.5, 1.0, 3.0)
MEANS = [complex(np.mean(np.cos(t * X)), np.mean(np.sin(t * X))) for t in TS]
EXACT = [1 / complex(1, -t) for t in TS]
assert all(abs(m - e) < 0.1 for m, e in zip(MEANS, EXACT))

ALT = ("Three panels, each with a unit circle and its two axes. (a) The points crowd on the upper right arc, and "
       "their mean is close to the circle. (b) The points spread over the upper half, and the mean is nearer the "
       "centre. (c) The points spread around the whole circle, and the mean is close to the centre.")


@figure("p3-chf-circle", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def circle(a, b, c):
    for cv, t, m, e in zip((a, b, c), TS, MEANS, EXACT):
        cv.segment((-1.2, 0), (1.2, 0), color="muted", width=0.4)
        cv.segment((0, -1.2), (0, 1.2), color="muted", width=0.4)
        cv.circle((0, 0), 1, color="muted", width=0.5)
        for x in X:
            cv.point((math.cos(t * x), math.sin(t * x)), color="series1", r=0.8)
        cv.point((e.real, e.imag), color="series2", r=2.4, hollow=True)
        cv.point((m.real, m.imag), color="series2", r=1.6)
        cv.caption = rf"$t = {t:g}$"
