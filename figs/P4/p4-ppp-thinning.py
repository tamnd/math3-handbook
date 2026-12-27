"""P4, Chapter 5, fig:ppp-thinning. A Poisson process thinned with the probability p(x, y) = x, numpy seed 3.

A simulated Poisson process of rate 200 on the unit square. Each point is kept with the probability equal to its
first coordinate. Panel (a) draws the kept points filled and the others open. Panel (b) draws the numbers of kept
points in ten vertical strips as bars, with the means 20 x at the middle of each strip. The program checks that the
means add up to 100 and that each count is within three standard deviations of its mean.
"""

import math

import numpy as np

from _ppp import bar
from mhb.figlib import FULL, figure

rng = np.random.default_rng(3)
P = rng.random((rng.poisson(200), 2))
KEPT = rng.random(len(P)) < P[:, 0]
COUNT = [int((KEPT & (P[:, 0] >= k / 10) & (P[:, 0] < (k + 1) / 10)).sum()) for k in range(10)]
MEAN = [20 * (k + 0.5) / 10 for k in range(10)]
assert sum(COUNT) == KEPT.sum() and abs(sum(MEAN) - 100) < 1e-9
assert all(abs(c - m) < 3 * math.sqrt(m) for c, m in zip(COUNT, MEAN))

ALT = (f"Two panels. (a) {len(P)} points in the unit square. The {int(KEPT.sum())} kept points are filled and lie "
       f"mostly on the right. The others are open circles, mostly on the left. (b) Bars for the kept points in ten "
       "vertical strips, which on the whole grow from left to right, and dots for the means on the line 20x.")


@figure("p4-ppp-thinning", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def thinning(a, b):
    a.view(-0.13, 1.13, -0.03, 1.03)
    a.curve([(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)], color="ink", width=0.6)
    for (x, y), k in zip(P, KEPT):
        q = (float(x), float(y))
        if k:
            a.point(q, color="series1", r=1.3)
        else:
            a.point(q, color="series2", r=1.3, hollow=True)
    b.axes(0, 1.05, 0, 27, xlabel="x", ylabel="", xticks=[0, 0.5, 1], yticks=[0, 10, 20], over=0.02,
           origin=(0, 0), zero="")
    for k, c in enumerate(COUNT):
        bar(b, k / 10, (k + 1) / 10, c, "series1")
    for k, m in enumerate(MEAN):
        b.point((k / 10 + 0.05, m), color="ink", r=1.8)
