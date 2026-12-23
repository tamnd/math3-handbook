"""G12, Chapter 2, fig:gexp-derivative.

The group of the maps x -> a x + b with a > 0. Left: the curve X(t) = (0.7 + 0.8 t - 0.5 t^2, 1.5 - 0.6 t - 0.4 t^2) in
the Lie algebra, with the coordinate x upward and y to the right, and X'(0). Right: the image under exp, with a
upward and b to the right, the velocity of exp X(t) at t = 0 (solid), and d(L_{exp X}) X' (dashed). The arrows
are 0.6 times the vectors.

The program checks the velocity by a difference quotient against d(L_g) beta(ad X) X', and that the two arrows on the
right have the same a component but differ by more than 1 in the b component.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def curve(t):
    return np.array([0.7 + 0.8 * t - 0.5 * t * t, 1.5 - 0.6 * t - 0.4 * t * t])


def expo(v):
    x, y = v
    return np.array([math.exp(x), y * (math.expm1(x) / x if abs(x) > 1e-9 else 1.0)])


X, D = curve(0), np.array([0.8, -0.6])
G, h = expo(X), 1e-5
VEL = (expo(curve(h)) - expo(curve(-h))) / (2 * h)
WRONG = G[0] * D
ad = np.array([[0.0, 0.0], [-X[1], X[0]]])
beta, term = np.zeros((2, 2)), np.eye(2)
for k in range(30):
    beta += term / math.factorial(k + 1)
    term = -term @ ad
assert np.allclose(G[0] * beta @ D, VEL, atol=1e-7)
assert abs(VEL[0] - WRONG[0]) < 1e-7 and VEL[1] - WRONG[1] > 1
TS = np.linspace(-1.7, 1.25, 90)
S = 0.6
ALT = ("Two planes with a curve in each. In the left one an arrow is tangent to the curve at a marked point. In the right one "
       "a solid arrow is tangent to the image curve, and a dashed arrow from the same point goes to the left of the curve.")


def flip(p):
    return (p[1], p[0])


@figure("g12-gexp-derivative", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def picture(l, r):
    l.path([(-0.4, 0), (2.5, 0)], color="ink", width=0.5, arrow="->", layer=0)
    l.path([(0, -2.0), (0, 1.6)], color="ink", width=0.5, arrow="->", layer=0)
    l.label((2.5, 0), "y", pos="below", gap=3)
    l.label((0, 1.6), "x", pos="right", gap=3)
    l.curve([flip(curve(t)) for t in TS])
    l.arrow(flip(X), flip(X + S * D), color="ink", width=1.2)
    l.point(flip(X), r=1.9)
    l.label(flip(X), "X(t)", pos="right", gap=4)
    l.label(flip(X + S * D), "X'(t)", pos="above left", gap=2)
    r.path([(-0.4, 0), (3.1, 0)], color="ink", width=0.5, arrow="->", layer=0)
    r.path([(0, -0.1), (0, 3.3)], color="ink", width=0.5, arrow="->", layer=0)
    r.label((3.1, 0), "b", pos="below", gap=3)
    r.label((0, 3.3), "a", pos="right", gap=3)
    r.point((0, 1), "e", pos="left", r=1.9)
    r.curve([flip(expo(curve(t))) for t in TS])
    r.arrow(flip(G), flip(G + S * WRONG), color="ink", width=1.0, dash="dashed")
    r.arrow(flip(G), flip(G + S * VEL), color="ink", width=1.2)
    r.point(flip(G), r=1.9)
    r.label(flip(G), r"\exp X(t)", pos="right", gap=4)
    l.caption, r.caption = "the Lie algebra", "the group"
