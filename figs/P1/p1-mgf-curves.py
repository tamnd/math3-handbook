"""P1, Chapter 9, fig:gf-mgf-curves. Moment generating functions of several laws.

Panel (a): the mgfs of N(0, 1), Unif(-sqrt 3, sqrt 3) and the law of +-1 with probability 1/2 each, which all have
the mean 0 and the variance 1: exp(t^2/2), sinh(sqrt3 t)/(sqrt3 t) and cosh t. The program checks M(0) = 1, M'(0) = 0
and M''(0) = 1 for each by finite differences. Panel (b): 1/(1 - t) for Exp(1) and 1/(1 - t)^2 for Gamma(2, 1), cut
at the height 6, with the dashed line t = 1.
"""

import math

from mhb.figlib import FULL, figure, style

R3 = math.sqrt(3)


def normal(t):
    return math.exp(t * t / 2)


def uniform(t):
    return 1.0 if t == 0 else math.sinh(R3 * t) / (R3 * t)


def pm1(t):
    return math.cosh(t)


h = 1e-3
for M in (normal, uniform, pm1):
    assert abs(M(0) - 1) < 1e-12
    assert abs((M(h) - M(-h)) / (2 * h)) < 1e-9
    assert abs((M(h) - 2 * M(0) + M(-h)) / (h * h) - 1) < 1e-5


def expo(t):
    return 1 / (1 - t)


def gamma2(t):
    return 1 / (1 - t) ** 2


assert abs(expo(0.5) - 2) < 1e-12 and abs(gamma2(0.5) - 4) < 1e-12

ALT = ("Two panels. (a) Three U shaped curves through the point (0, 1) that touch there and spread apart for large "
       "t; the normal one is the highest. (b) Two increasing curves through (0, 1) that shoot up near the dashed "
       "vertical line t = 1.")


@figure("p1-mgf-curves", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def mgf_curves(a, b):
    a.axes(-1.6, 2.4, 0, 3.3, xlabel="t", ylabel="", xticks=[-1, 1], yticks=[2, 3], origin=(0, 0))
    a.function(pm1, -1.5, 1.5, color="muted", width=style.VECTOR)
    a.function(uniform, -1.5, 1.5, color="ink", width=style.VECTOR, dash="dashed")
    a.function(normal, -1.5, 1.5, color="accent", width=style.CURVE)
    a.label((1.5, normal(1.5)), r"\text{normal}", pos="right", size="scriptsize", color="accent")
    a.label((1.5, uniform(1.5)), r"\text{uniform}", pos="right", size="scriptsize")
    a.label((1.5, pm1(1.5)), r"\pm 1", pos="below right", size="scriptsize", color="muted")
    a.point((0, 1), r=1.4)
    a.caption = "mean 0, variance 1"
    b.axes(-2, 1.3, 0, 6.3, xlabel="t", ylabel="", xticks=[-1, 1], yticks=[2, 4], origin=(0, 0))
    b.segment((1, 0), (1, 6.2), color="muted", width=style.GRID, dash="dashed")
    b.function(expo, -2, 0.99, ymax=6, color="ink", width=style.VECTOR)
    b.function(gamma2, -2, 0.99, ymax=6, color="accent", width=style.CURVE)
    b.label((-1.4, expo(-1.4)), r"1/(1 - t)", pos="above", size="scriptsize")
    b.label((0.57, gamma2(0.57)), r"1/(1 - t)^2", pos="left", size="scriptsize", color="accent")
    b.point((0, 1), r=1.4)
    b.caption = r"$\operatorname{Exp}(1)$ and $\operatorname{Gamma}(2, 1)$"
