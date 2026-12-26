"""P7, Chapter 2, fig:dcsn-posterior-loss. The posterior law Beta(3, 9) with its mean, its median and a tail, and the
posterior loss of an estimate for the squared and for the absolute loss.

The program finds the median by bisection of a binomial sum, checks the mean and the tail with a fine sum, and checks
that the two losses are smallest at the mean and at the median.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = 1 / (math.gamma(3) * math.gamma(9) / math.gamma(12))
H = 1e-4
GRID = (np.arange(10000) + 0.5) * H
DENS = C * GRID**2 * (1 - GRID) ** 8
MASS = DENS * H


def below(p):
    """The chance of at most p under Beta(3, 9), as the chance of at least 3 heads in 11 tosses."""
    return sum(math.comb(11, k) * p**k * (1 - p) ** (11 - k) for k in range(3, 12))


LO, HI = 0.0, 1.0
for _ in range(50):
    MID = (LO + HI) / 2
    LO, HI = (MID, HI) if below(MID) < 0.5 else (LO, MID)
MEAN, MEDIAN, TAIL = 0.25, LO, 1 - below(0.5)
assert abs(np.sum(MASS) - 1) < 1e-6 and abs(np.sum(GRID * MASS) - MEAN) < 1e-6
assert abs(MEDIAN - 0.236) < 5e-4 and abs(TAIL - 0.033) < 5e-4

AS = np.linspace(0, 0.6, 121)
SQUARE = [float(np.sum((GRID - a) ** 2 * MASS)) for a in AS]
ABSOLUTE = [float(np.sum(np.abs(GRID - a) * MASS)) for a in AS]
assert abs(AS[int(np.argmin(SQUARE))] - MEAN) < 0.003 and abs(AS[int(np.argmin(ABSOLUTE))] - MEDIAN) < 0.003

ALT = ("(a) A density on [0, 1] with one top near 0.2 and a tail to the right. A solid vertical line is at 0.25 and a "
       "dashed one a little to the left, at 0.236. The small area to the right of 1/2 is shaded. (b) Two curves over "
       "the estimate a from 0 to 0.6: a flat parabola with its lowest point at 0.25, and above it a dashed convex "
       "curve with its lowest point at 0.236.")


def dens(p):
    return C * p**2 * (1 - p) ** 8


@figure("p7-dcsn-posterior-loss", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def posterior(a, b):
    a.axes(0, 1, 0, 3.6, xlabel="p", ylabel="", xticks=[0.5, 1], yticks=(), over=0.03)
    tail = [(float(p), dens(p)) for p in np.linspace(0.5, 1, 60)]
    a.region([(0.5, 0), *tail, (1, 0)], k=0.5)
    a.curve([(float(p), dens(p)) for p in np.linspace(0, 1, 161)])
    a.segment((MEAN, 0), (MEAN, dens(MEAN)), color="ink", width=1.0)
    a.segment((MEDIAN, 0), (MEDIAN, dens(MEDIAN)), color="ink", width=1.0, dash="dashed")
    a.label((0.56, 0.35), "0.033", pos="above right", size="footnotesize")
    a.caption = "posterior law"
    b.axes(0, 0.6, 0, 0.36, xlabel="a", ylabel="", xticks=[0.25, 0.5], yticks=[0.1, 0.2, 0.3], over=0.02)
    b.curve([(float(x), y) for x, y in zip(AS, SQUARE)])
    b.curve([(float(x), y) for x, y in zip(AS, ABSOLUTE)], color="ink", dash="dashed", width=1.0)
    b.point((MEAN, float(np.interp(MEAN, AS, SQUARE))), color="accent")
    b.point((MEDIAN, float(np.interp(MEDIAN, AS, ABSOLUTE))), color="ink")
    b.label((0.48, 0.25), "absolute loss", pos="above left", math=False, size="footnotesize")
    b.label((0.42, 0.045), "squared loss", pos="above left", color="accent", math=False, size="footnotesize")
    b.caption = "posterior loss"
