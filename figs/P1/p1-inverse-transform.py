"""P1, Chapter 13, fig:inverse-transform. The inverse transform for the exponential law with the rate 1.

Panel (a): the distribution function F(x) = 1 - e^{-x}. Eight uniform numbers u on the vertical axis, from numpy's
default generator with the seed 13, go across to the curve and down to x = F^{-1}(u) = -ln(1 - u). Equal gaps in u
give wide gaps in x where F is flat. Panel (b): the histogram of 10^4 samples -ln(1 - U), with bins of width 0.25 and
heights scaled to a density, against the density e^{-x}. The program checks that the sample mean is within 0.03 of 1
and that the largest gap between the histogram and the density is less than 0.06.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(13)
US = np.sort(RNG.random(8))
N = 10_000
X = -np.log1p(-RNG.random(N))
W = 0.25
EDGES = np.arange(0, 4 + W / 2, W)
HIST = np.histogram(X, bins=EDGES)[0] / (N * W)
assert abs(X.mean() - 1) < 0.03, X.mean()
assert max(abs(h - (math.exp(-a) - math.exp(-a - W)) / W) for a, h in zip(EDGES, HIST)) < 0.06

ALT = ("Two panels. (a) The rising curve 1 - e^{-x} from 0 toward 1. Eight short horizontal lines start at points on "
       "the vertical axis, meet the curve, and drop to points on the horizontal axis; the points on the horizontal "
       "axis spread out toward the right. (b) A histogram that falls from about 0.9 near 0, with the curve e^{-x} "
       "through the tops of its bars.")


@figure("p1-inverse-transform", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def inverse(a, b):
    a.axes(0, 4.2, 0, 1.08, xlabel="x", ylabel="u", xticks=[1, 2, 3, 4], yticks=[0.5, 1], origin=(0, 0),
           over=0.0)
    a.function(lambda x: 1 - math.exp(-x), 0, 4.2, color="accent", width=style.CURVE)
    a.segment((0, 1), (4.2, 1), color="muted", dash="dashed", width=style.CONSTR)
    for u in US:
        x = -math.log1p(-u)
        a.path([(0, u), (x, u), (x, 0)], color="muted", width=style.CONSTR)
        a.point((0, u), color="ink", r=1.4)
        a.point((x, 0), color="accent", r=1.4)
    a.caption = r"$x = F^{-1}(u)$"
    b.axes(0, 4.2, 0, 1.08, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], origin=(0, 0), zero="",
           over=0.0)
    for lo, h in zip(EDGES, HIST):
        b.polygon([(lo, 0), (lo + W, 0), (lo + W, h), (lo, h)], fill="light", color="muted", width=style.CONSTR)
    b.function(lambda x: math.exp(-x), 0, 4.2, color="accent", width=style.CURVE)
    b.caption = r"$10^4$ samples and $e^{-x}$"
