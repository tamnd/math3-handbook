"""T3, Chapter 9, fig:anex-kloosterman. The histogram of S(1, b; p)/(2 sqrt p) for p = 1009 and b = 1, ..., 1008.

The program checks Weil's bound, the largest value 62.9188, the fourth moment 2p^3 - 3p^2 - 3p - 1, and the distance of
each bar from the half ellipse."""

from math import asin, pi, sqrt

import numpy as np

from _anex import kloosterman
from mhb.figlib import WIDE, figure

P, BINS = 1009, 20
S = kloosterman(P)
assert abs(np.abs(S).max() - 62.9188) < 1e-3 < 2 * sqrt(P) - np.abs(S).max()
assert abs((S ** 4).sum() / (2 * P ** 3 - 3 * P ** 2 - 3 * P - 1) - 1) < 1e-9
count, edge = np.histogram(S / (2 * sqrt(P)), BINS, (-1, 1))
bars = count / count.sum() * BINS / 2
area = lambda x: (x * sqrt(1 - x * x) + asin(x)) / pi
ideal = [(area(b) - area(a)) * BINS / 2 for a, b in zip(edge.round(9), edge.round(9)[1:])]
print("largest distance", max(abs(bars - ideal)))
assert max(abs(bars - ideal)) < 0.13
ALT = ("A histogram with 20 bars from -1 to 1. The bars are lowest at the two ends and highest in the middle, with heights up to "
       "about 0.7. A dashed half ellipse with the height 0.64 at 0 follows the tops of the bars.")


@figure("t3-anex-kloosterman", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def histogram(c):
    for a, b, h in zip(edge, edge[1:], bars):
        c.region([(a, 0), (b, 0), (b, h), (a, h)], k=0.8, edge="white", width=0.5)
    c.axes(-1, 1, 0, 0.75, xlabel="", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0.25, 0.5], origin=(-1.08, 0), over=0.05,
           zero="")
    t = np.linspace(-1, 1, 201)
    c.curve([(x, 2 / pi * sqrt(max(0, 1 - x * x))) for x in t], color="ink", width=1.0, dash="dashed")
