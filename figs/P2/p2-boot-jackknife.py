"""P2, Chapter 9, fig:boot-jackknife (07-boot-jackknife.md). Leave-one-out estimates for the sleep data.

Top row: the ten leave-one-out means (15.8 - x_i)/9 of the sleep data around the mean 1.58. Bottom row: the ten
leave-one-out medians. The two middle values of the data are both 1.3, so every leave-one-out median is 1.3 and the
jackknife standard error of the median is 0. The program checks these values and the jackknife standard error of
the mean, s/sqrt(n) = 0.389.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

X = np.array([1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4])
N = 10
LOO = [np.delete(X, i) for i in range(N)]
MEANS = np.array([v.mean() for v in LOO])
MEDS = np.array([np.median(v) for v in LOO])
assert np.allclose(MEANS, (15.8 - X) / 9) and np.allclose(MEDS, 1.3)
SEJ = math.sqrt((N - 1) / N * ((MEANS - MEANS.mean()) ** 2).sum())
assert abs(SEJ - X.std(ddof=1) / math.sqrt(N)) < 1e-12 and abs(SEJ - 0.389) < 0.0005

ALT = ("Two rows of dots on a scale from 1.1 to 1.9. Top row: ten leave-one-out means spread from 1.24 to 1.76 "
       "around a mark at 1.58, with two dots on top of each other at 1.61. Bottom row: all ten leave-one-out medians "
       "fall on one point at 1.3, drawn as a stack.")


@figure("p2-boot-jackknife", size=(FULL, 1.5), aspect="auto", alt=ALT)
def jack(a):
    a.axes(1.1, 1.9, -0.3, 2.3, xlabel="", ylabel="", xticks=[1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8], yticks=[],
           origin=(1.1, -0.3), zero="", over=0.05)
    seen = {}
    for v in MEANS:
        k = seen.get(round(v, 3), 0)
        seen[round(v, 3)] = k + 1
        a.point((float(v), 1.6 + 0.15 * k), color="accent", r=1.5)
    a.segment((1.58, 1.35), (1.58, 2.15), color="ink", width=style.CTRL, dash="dashed")
    a.text((1.12, 1.6), "means", pos="right", size="scriptsize")
    for k in range(N):
        a.point((1.3, 0.1 + 0.09 * k), color="accent", r=1.3)
    a.text((1.12, 0.4), "medians", pos="right", size="scriptsize")
