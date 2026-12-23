"""P8, Chapter 4, fig:tcd-exponent. The least value of r^(-lambda) e^((1 - lambda)^2/4) and the line 2 - r.

The least value is e^(1/4) for r <= e^(-1/2) and r^(-1 - log r) for larger r. The program compares this formula with
the minimum over a grid of lambda, and checks that it is not above 2 - r on a grid of r.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

CUT = math.exp(-0.5)


def least(r):
    lam = max(0.0, 1 + 2 * math.log(r))
    return r**-lam * math.exp((1 - lam) ** 2 / 4)


R = np.linspace(0.005, 1, 200)
LAM = np.linspace(0, 1, 4001)
for r in R:
    grid = (r**-LAM * np.exp((1 - LAM) ** 2 / 4)).min()
    assert least(r) <= grid + 1e-12 and math.isclose(least(r), grid, rel_tol=1e-6)
    assert least(r) <= 2 - r + 1e-12
assert math.isclose(least(1.0), 1) and math.isclose(least(0.3), math.exp(0.25))
assert math.isclose(CUT, 0.607, abs_tol=5e-4) and math.isclose(math.exp(0.25), 1.284, abs_tol=5e-4)

ALT = ("Two curves over r from 0 to 1. The dashed line falls from 2 to 1. The solid curve is constant at 1.28 up to "
       "r = 0.607, and then it falls to 1 at r = 1, where a dot marks the "
       "point at which it meets the line. A thin vertical line is at r = 0.607.")


@figure("p8-tcd-exponent", size=(WIDE * 0.75, 1.9), aspect="auto", alt=ALT)
def exponent(a):
    a.axes(0, 1.02, 0.8, 2.05, xlabel="r", ylabel="", xticks=[CUT, 1], xticklabels=["e^{-1/2}", "1"],
           yticks=[1, 1.5, 2], origin=(0, 0.8), over=0.04)
    a.segment((CUT, 0.8), (CUT, least(CUT)), color="muted", width=0.5)
    a.curve([(r, 2 - r) for r in (0, 1)], color="ink", width=1.0, dash="dashed")
    a.curve([(0, math.exp(0.25))] + [(r, least(r)) for r in R], color="accent", width=1.2)
    a.point((1, 1), color="ink", r=1.4)
    a.label((0.3, 1.70), "2 - r", pos="above right")
