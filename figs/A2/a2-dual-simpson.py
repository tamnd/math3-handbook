"""A2, Chapter 3, fig:dual-simpson. Simpson's rule is exact on cubics.

The nodes 0, 1/2, 1 have the Lagrange polynomials l_0, l_1, l_2, and their integrals over [0, 1] are the weights 1/6,
2/3, 1/6 (the values in the Go tests). So the rule (g(0) + 4 g(1/2) + g(1)) / 6 integrates exactly every polynomial
of degree at most 2, the span of l_0, l_1, l_2, and also every cubic, since x^3 - 3x^2/2 + x/2 vanishes at the nodes
and has integral 0. The figure draws a cubic g and the parabola p that agrees with g at the three nodes: the areas
under them are equal, although the curves differ. The program checks that g and p agree at the nodes, that the two
integrals equal the rule, and the rule on x^4, which gives 5/24 in place of 1/5.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import WIDE, figure, style


def integ(coef):
    """The integral over [0, 1] of the polynomial with coefficients from the constant up."""
    return sum(Fr(c) / (j + 1) for j, c in enumerate(coef))


def rule(g):
    return (g(Fr(0)) + 4 * g(Fr(1, 2)) + g(Fr(1))) / 6


G = [Fr(1, 2), Fr(3), Fr(-6), Fr(7, 2)]          # g(x) = 1/2 + 3x - 6x^2 + 7x^3/2


def g(x):
    return sum(c * x**j for j, c in enumerate(G))


# p is the parabola through (0, g(0)), (1/2, g(1/2)), (1, g(1)); g - p is a multiple of x(x - 1/2)(x - 1).
K = G[3]
P = [G[0], G[1] - K * Fr(1, 2), G[2] + K * Fr(3, 2)]


def p(x):
    return sum(c * x**j for j, c in enumerate(P))


for x in (Fr(0), Fr(1, 2), Fr(1)):
    assert g(x) == p(x)
assert integ(G) == integ(P) == rule(g)
assert rule(lambda x: x**4) == Fr(5, 24) and integ([0, 0, 0, 0, 1]) == Fr(1, 5)
assert all(g(Fr(k, 100)) > 0 for k in range(101))

ALT = ("Over the interval from 0 to 1, a cubic curve g in one colour and a parabola p in a second colour, dashed. The "
       "two curves meet at x = 0, x = 1/2 and x = 1, marked with dots. The region under g is shaded. Between the "
       "nodes the cubic lies above the parabola on one side and below it on the other, so the two areas are equal.")


@figure("a2-dual-simpson", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def simpson(c):
    xs = np.linspace(0.0, 1.0, 200)
    gf = lambda x: float(g(Fr(x).limit_denominator(10**6)))  # noqa: E731
    pf = lambda x: float(p(Fr(x).limit_denominator(10**6)))  # noqa: E731
    pts = [(0.0, 0.0)] + [(x, gf(x)) for x in xs] + [(1.0, 0.0)]
    c.axes(-0.12, 1.18, -0.1, 1.3, xlabel="x", ylabel="y", xticks=(0.5, 1), yticks=(1,))
    c.region(pts, color="series1", k=0.88)
    c.function(gf, 0.0, 1.0, color="series1", width=style.CURVE)
    c.function(pf, 0.0, 1.0, color="series2", width=style.CURVE, dash="dashed")
    for x in (0.0, 0.5, 1.0):
        c.point((x, gf(x)), color="ink", r=2.0)
    c.label((1.0, gf(1.0)), "g", pos="right", color="series1")
    c.label((0.78, pf(0.78)), "p", pos="below right", color="series2")
