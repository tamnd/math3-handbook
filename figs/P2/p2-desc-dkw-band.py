"""P2, Chapter 1, fig:desc-dkw-band (05-desc-glivenko.md). The DKW band for 100 simulated waiting times.

The sample is 100 values of the exponential law with rate 1 (numpy default_rng, seed 0). The band is
F_n +- eps with eps = sqrt(ln 40 / 200) = 0.136, the half width for alpha = 0.05, cut at 0 and 1. The true
distribution function 1 - e^{-x} is dashed. The program checks that D_n < eps, so F stays inside the band.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N = 100
EPS = math.sqrt(math.log(40) / (2 * N))
assert abs(EPS - 0.136) < 5e-4
XS = np.sort(np.random.default_rng(0).exponential(size=N))
RIGHT = 6.5
assert XS.max() < RIGHT


def F(x):
    return 1 - math.exp(-x)


DN = max(max((i + 1) / N - F(x), F(x) - i / N) for i, x in enumerate(XS))
assert DN < EPS


def steps(shift):
    """The step function F_n + shift, cut to [0, 1], as a path from x = 0 to RIGHT."""
    cut = lambda y: min(1.0, max(0.0, y))
    pts = [(0.0, cut(shift))]
    for i, x in enumerate(XS):
        pts += [(float(x), cut(i / N + shift)), (float(x), cut((i + 1) / N + shift))]
    pts.append((RIGHT, cut(1 + shift)))
    return pts


ALT = ("Over x from 0 to 6.5, a rising step function with 100 steps from 0 to 1, inside a shaded band that "
       "reaches 0.136 above and below it, cut at 0 and 1. The dashed curve 1 - e^(-x) stays inside the band.")


@figure("p2-desc-dkw-band", size=(FULL, 2.1), aspect="auto", alt=ALT)
def band(a):
    a.axes(0, RIGHT, 0, 1, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1], over=0.2)
    a.region(steps(EPS) + steps(-EPS)[::-1], color="accent", k=0.8)
    a.curve(steps(0.0), color="accent", width=style.VECTOR)
    a.function(F, 0, RIGHT, color="ink", width=style.CURVE, dash="dashed")
    a.label((2.2, F(2.2)), r"1 - e^{-x}", pos="above", size="footnotesize")
