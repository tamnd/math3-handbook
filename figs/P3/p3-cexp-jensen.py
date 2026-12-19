"""P3, Chapter 9, fig:cexp-jensen. The conditional Jensen inequality for phi(x) = x^2 and X(w) = w + sin(4 pi w)/2.

The cells are [0, 1/2) and [1/2, 1). On each cell the program computes E[X | G] and E[X^2 | G] as means over 20000
midpoints, and checks E[X | G] = 1/4 and 3/4 and E[X^2 | G] > E[X | G]^2. Panel (a) draws X^2 with the two step
functions. Panel (b) draws the points (X(w), X(w)^2) for 40 values of w in each cell, the parabola, and the two
centres of mass.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def X(w):
    return w + 0.5 * np.sin(4 * math.pi * w)


CELLS = [(0.0, 0.5), (0.5, 1.0)]
M = 20_000
MEAN, MEAN2 = [], []
for lo, hi in CELLS:
    w = lo + (np.arange(M) + 0.5) * (hi - lo) / M
    MEAN.append(float(X(w).mean()))
    MEAN2.append(float((X(w) ** 2).mean()))
assert abs(MEAN[0] - 0.25) < 1e-6 and abs(MEAN[1] - 0.75) < 1e-6
assert all(m2 > m * m + 0.05 for m, m2 in zip(MEAN, MEAN2))

ALT = ("Two panels. (a) The wavy graph of X squared, with two solid steps at the cell averages of X squared and two "
       "lower dashed steps at the squares of the cell averages of X. (b) A parabola with two groups of dots on it, "
       "one for each cell, and a large dot for each group that lies above the parabola.")

SER = ["series1", "series2"]


@figure("p3-cexp-jensen", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def jensen(a, b):
    a.axes(0, 1, 0, 1.6, xlabel=r"\omega", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1, 1.5], over=0.05)
    a.function(lambda w: float(X(w)) ** 2, 0, 1, n=400, color="muted", width=0.6)
    for (lo, hi), m, m2, col in zip(CELLS, MEAN, MEAN2, SER):
        a.segment((lo, m2), (hi, m2), color=col, width=1.1)
        a.segment((lo, m * m), (hi, m * m), color=col, width=1.1, dash="dashed")
    a.caption = r"$X^2$ and the two step functions"
    b.axes(-0.3, 1.3, 0, 1.6, xlabel="x", ylabel="", xticks=[0, 0.5, 1], yticks=[0.5, 1, 1.5], over=0.05)
    b.function(lambda x: x * x, -0.25, 1.26, color="muted", width=0.6)
    for (lo, hi), m, m2, col in zip(CELLS, MEAN, MEAN2, SER):
        w = lo + (np.arange(40) + 0.5) * (hi - lo) / 40
        for x in X(w):
            b.point((float(x), float(x) ** 2), color=col, r=1.0)
        b.point((m, m2), color=col, r=2.6)
    b.label((MEAN[0], MEAN2[0]), r"\text{centre}", pos="above left", size="footnotesize", color="series1")
    b.caption = r"the points $(X, X^2)$ and their centres"
