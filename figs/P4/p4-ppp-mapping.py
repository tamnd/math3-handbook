"""P4, Chapter 5, fig:ppp-mapping. The distances from the origin of a Poisson process in the plane, numpy seed 2.

A simulated Poisson process of rate 40 in the unit disc: a Poisson number of mean 40 pi of uniform points. Panel (a)
draws the points and the circles of the radii 0.25, 0.5, 0.75 and 1. Panel (b) draws the distances as ticks below the
axis, the counts in the four rings as bars and the means 40 pi (r2^2 - r1^2) as dots. The program checks that the
means add up to 40 pi and that each count is within three standard deviations of its mean.
"""

import math

import numpy as np

from _ppp import bar
from mhb.figlib import FULL, figure

rng = np.random.default_rng(2)
n = rng.poisson(40 * math.pi)
R, ANG = np.sqrt(rng.random(n)), 2 * math.pi * rng.random(n)
RAD = [0, 0.25, 0.5, 0.75, 1]
COUNT = [int(((R >= s) & (R < t)).sum()) for s, t in zip(RAD, RAD[1:])]
MEAN = [40 * math.pi * (t * t - s * s) for s, t in zip(RAD, RAD[1:])]
assert sum(COUNT) == n and abs(sum(MEAN) - 40 * math.pi) < 1e-9
assert all(abs(c - m) < 3 * math.sqrt(m) for c, m in zip(COUNT, MEAN))

ALT = (f"Two panels. (a) {n} points in the unit disc, with circles of the radii 0.25, 0.5, 0.75 and 1. (b) Ticks at "
       "the distances of the points from the origin, denser towards 1. Above them bars for the counts in the four "
       f"rings, {', '.join(map(str, COUNT))}, with dots at the means 7.9, 23.6, 39.3 and 55.0.")
assert [round(m, 1) for m in MEAN] == [7.9, 23.6, 39.3, 55.0]


@figure("p4-ppp-mapping", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def mapping(a, b):
    k = 1.17                     # the panels are wider than high; keep the circles round
    a.view(-1.06 * k, 1.06 * k, -1.06, 1.06)
    for r in RAD[1:]:
        a.circle((0, 0), r, color="muted", width=0.5)
    for r, t in zip(R, ANG):
        a.point((float(r * math.cos(t)), float(r * math.sin(t))), color="series1", r=1.1)
    b.axes(0, 1.06, -9, 68, xlabel="r", ylabel="", xticks=RAD[1:],
           yticks=[0, 20, 40, 60], over=0.02, origin=(0, -9), zero="")
    b.segment((0, 0), (1, 0), color="muted", width=0.4)
    for s, t, c, m in zip(RAD, RAD[1:], COUNT, MEAN):
        bar(b, s, t, c, "series1")
        b.point(((s + t) / 2, m), color="series2", r=2)
    for r in R:
        b.segment((float(r), -7), (float(r), -2), color="series1", width=0.4)
