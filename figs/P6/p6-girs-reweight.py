"""P6, Chapter 7, fig:girs-reweight. The weights of Girsanov on the paths of B.

(a) Twenty paths of B on [0, 20] with 2000 steps each, from SplitMix64 with the seed 721. The seventeen paths whose grid
maximum reaches 1 are drawn with an opacity that grows with the weight e^{-1/2 - tau/8} of their grid passage time tau;
the three others are light. (b) The weight e^{-1/2 - tau/8} for 0 <= tau <= 20, with a dot at the passage time of each
path of (a) that reaches 1. The program checks e^{-1/2} = 0.6065 and the count of passages.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _girs import curve, paths, thin

T, STEPS = 20.0, 2000
TIMES = np.linspace(0, T, STEPS + 1)
B = paths(721, 20, STEPS, T)
HIT = B.max(axis=1) >= 1
TAU = [float(TIMES[np.argmax(row >= 1)]) if hit else None for row, hit in zip(B, HIT)]


def weight(tau):
    return math.exp(-0.5 - tau / 8)


assert int(HIT.sum()) == 17 and -12 < B.min() and B.max() < 13
assert abs(weight(0) - 0.6065) < 5e-5 and min(t for t in TAU if t is not None) > 0

ALT = ("Two panels. The first one shows twenty random paths from 0 on the time interval from 0 to 20, spreading out to "
       "between about -11 and 12, with a horizontal line at the height 1. Seventeen paths cross the line, most of them "
       "early, and these are drawn dark and thick, while the few that cross it late are paler and thinner; three paths "
       "that stay below the line are light grey. The second one shows a falling curve from about 0.61 at 0 to about "
       "0.05 at 20, with seventeen dots on it, crowded near the left end and a few spread to the right.")


@figure("p6-girs-reweight", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def reweight(a, b):
    a.axes(0, 20, -12, 13.5, xlabel="t", ylabel="", xticks=[5, 10, 15, 20], yticks=[-10, -5, 1, 5, 10], over=0.6,
           origin=(0, -12), zero="")
    for row, tau in zip(B, TAU):
        if tau is None:
            a.path(thin(TIMES, row, 200), color="light", width=0.4)
    for row, tau in sorted(zip(B, TAU), key=lambda p: -1 if p[1] is None else -p[1]):
        if tau is not None:
            share = (weight(tau) - weight(20)) / (weight(0) - weight(20))
            a.path(thin(TIMES, row, 200), color="series1", width=round(0.2 + 0.5 * share, 3),
                   opacity=round(0.15 + 0.85 * share, 3))
    a.path([(0, 1), (20, 1)], color="ink", width=0.5, dash="dashed")
    b.axes(0, 20, 0, 0.7, xlabel=r"\tau", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.2, 0.4, 0.6065],
           yticklabels=["0.2", "0.4", "0.61"], over=0.05)
    b.curve(curve(weight, 0, 20, 200), color="series1", width=1.0)
    for tau in TAU:
        if tau is not None:
            b.point((round(tau, 3), round(weight(tau), 4)), color="series2", r=1.4)
