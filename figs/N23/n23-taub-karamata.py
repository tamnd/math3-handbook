"""N23, Chapter 4, fig:taub-karamata. The function g of Karamata's proof between two polynomials of degree 10.

g is 0 for t < 1/e and 1/t for 1/e <= t <= 1. The polynomials are p <= g <= P. Their coefficients in the Chebyshev
polynomials T_k(2t - 1) come from a linear program that makes the integral of P least and the integral of p greatest.
The program moves P up and p down by 10^-5 and then checks both inequalities on a fine grid, and the integrals 0.710
and 1.340.
"""

import math

import numpy as np
from numpy.polynomial import chebyshev

from mhb.figlib import FULL, figure

UP = [1.11498, 0.493682, -0.773641, 0.08134, 0.500616, -0.313782, -0.067679, 0.243437, -0.012372, -0.14403, 0.146176]
LOW = [0.61355, 0.733564, -0.300821, -0.365892, 0.129185, 0.207558, -0.185525, -0.105011, 0.090679, 0.036435, -0.107363]
CUT = math.exp(-1)


def g(t):
    return 1 / t if t >= CUT else 0.0


def upper(t):
    return chebyshev.chebval(2 * t - 1, UP)


def lower(t):
    return chebyshev.chebval(2 * t - 1, LOW)


def integral(coef):
    return sum(a / (1 - k * k) for k, a in enumerate(coef) if k % 2 == 0)


_t = np.linspace(0, 1, 100001)
_g = np.where(_t < CUT, 0, 1 / np.maximum(_t, 0.1))
assert (upper(_t) >= _g).all() and (lower(_t) <= _g).all() and upper(CUT) >= math.e
assert abs(integral(UP) - 1.340) < 5e-4 and abs(integral(LOW) - 0.710) < 5e-4

ALT = ("The thick graph is 0 up to 1/e, jumps there to the height e, and then falls to 1 at t = 1. A curve above it has "
       "small waves over the part where the graph is 0, rises to about 2.86 near the jump, and then stays close to the "
       "graph. A curve below it also has small waves, some of them below 0, and rises to about 1.7 after the jump.")


@figure("n23-taub-karamata", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def karamata(c):
    c.axes(0, 1.03, -0.45, 3.0, xlabel="t", ylabel="", xticks=[CUT, 1], xticklabels=[r"\tfrac1e", "1"],
           yticks=[1, 2, math.e], yticklabels=["1", "2", "e"], over=0.04, zero="", origin=(0, 0))
    c.segment((CUT, 0), (CUT, math.e), color="muted", width=0.5, dash="dotted")
    c.function(upper, 0, 1, color="series2", width=0.9)
    c.function(lower, 0, 1, color="series3", width=0.9)
    c.segment((0, 0), (CUT, 0), color="series1", width=1.8)
    c.function(g, CUT, 1, color="series1", width=1.8)
    c.point((CUT, 0), color="series1", hollow=True, r=1.8)
    c.point((CUT, math.e), color="series1", r=1.8)
    c.label((0.24, float(upper(0.24))), "P", pos="above left", size="scriptsize", color="series2", gap=5)
    c.label((0.44, float(lower(0.44))), "p", pos="below right", size="scriptsize", color="series3", gap=5)
    c.label((0.62, g(0.62)), "g", pos="above right", size="scriptsize", color="series1", gap=5)
