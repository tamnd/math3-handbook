"""P7, Chapter 6, fig:dlth-quantile-expansion. The empirical distribution function of 40 standard normal values near the
quartile 0.6745. The line through (q, F_n(q)) with the slope f(q) = 0.3178 meets the height 0.75 at the point of Bahadur's
expansion. The program compares this point with the sample quantile.
"""

import math
from statistics import NormalDist

import numpy as np

from mhb.figlib import WIDE, figure

N, P = 40, 0.75
LAW = NormalDist()
Q = LAW.inv_cdf(P)
SLOPE = LAW.pdf(Q)
X = np.sort(np.random.default_rng(22).standard_normal(N))
LOW = float(np.sum(X <= Q)) / N
SAMPLE = float(X[math.ceil(N * P) - 1])
LINE = Q + (P - LOW) / SLOPE
assert abs(Q - 0.6745) < 5e-5 and abs(SLOPE - 0.3178) < 5e-5
assert abs(LOW - 0.675) < 1e-9 and abs(SAMPLE - 0.944) < 5e-4 and abs(LINE - 0.911) < 5e-4

LEFT, RIGHT = 0.1, 1.5
ALT = ("A step function rises near a thin smooth curve. At the quartile q the steps have the height 0.675, below the height p = 0.75. A dashed "
       "line goes up from there with the slope of the curve and meets the height p at 0.911, near the sample quantile 0.944.")


def steps():
    inside = [float(x) for x in X if LEFT < x < RIGHT]
    h = float(np.sum(X <= LEFT)) / N
    pts = [(LEFT, h)]
    for x in inside:
        pts += [(x, h), (x, h + 1 / N)]
        h += 1 / N
    return [*pts, (RIGHT, h)]


@figure("p7-dlth-quantile-expansion", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def expansion(c):
    c.axes(LEFT, RIGHT, 0.5, 0.95, xlabel="x", ylabel="", xticks=[Q, SAMPLE], xticklabels=["q", "\\hat q"], yticks=[LOW, P],
           yticklabels=["F_n(q)", "p"], over=0.03, zero="", origin=(LEFT, 0.5))
    c.helper((LEFT, P), (max(LINE, SAMPLE), P))
    c.helper((LEFT, LOW), (Q, LOW))
    c.helper((Q, 0.5), (Q, P))
    c.helper((SAMPLE, 0.5), (SAMPLE, P))
    c.curve([(LEFT + 0.02 * i, LAW.cdf(LEFT + 0.02 * i)) for i in range(71)], color="ink", width=0.6)
    c.curve(steps())
    c.segment((Q, LOW), (LINE + 0.15, P + 0.15 * SLOPE), color="ink", width=0.9, dash="dashed")
    c.point((Q, LOW), r=1.6)
    c.point((LINE, P), r=1.6)
