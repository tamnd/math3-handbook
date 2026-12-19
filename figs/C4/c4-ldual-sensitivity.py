"""C4, Chapter 4, fig:ldual-sensitivity. The optimal value function of a perturbed problem and its tangent.

The problem is: minimize x^2 + 1 subject to (x - 2)(x - 4) <= u. For -1 <= u <= 8 the feasible set is the interval
[3 - sqrt(1 + u), 3 + sqrt(1 + u)], and its point nearest to 0 is 3 - sqrt(1 + u), so
p*(u) = (3 - sqrt(1 + u))^2 + 1. For u >= 8 the point 0 is feasible and p*(u) = 1. The program checks this formula
against the minimum over a fine grid of x, checks that p* is convex on a grid (second differences), and that the
tangent t = 5 - 2u at u = 0 lies below the graph: the multiplier is lambda* = 2."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

U1 = 11.0


def p(u):
    return (3 - math.sqrt(1 + u)) ** 2 + 1 if u <= 8 else 1.0


X = np.linspace(-1, 7, 80001)
for u in np.linspace(-1, U1, 49):
    feas = X[(X - 2) * (X - 4) <= u]
    assert abs(p(u) - (feas ** 2 + 1).min()) < 1e-3
US = np.linspace(-1, U1, 1201)
V = [p(u) for u in US]
assert all(V[i - 1] - 2 * V[i] + V[i + 1] >= -1e-12 for i in range(1, len(V) - 1))
assert all(p(u) >= 5 - 2 * u - 1e-12 for u in US) and p(0) == 5 and p(-1) == 10

ALT = ("Axes u and t. A convex curve in the accent colour starts at (-1, 10), falls through (0, 5) and reaches the "
       "height 1 at u = 8, then runs horizontally at height 1. A dashed line of slope -2 touches the curve at (0, 5) "
       "and lies below it.")


@figure("c4-ldual-sensitivity", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def sensitivity(c):
    c.view(-2.0, U1 + 0.8, -2.0, 11.6)
    c.axes(-1.6, U1, -1.2, 11, xlabel="u", ylabel="t", xticks=[-1, 4, 8], yticks=[1, 5, 10])
    c.line((0, 5), (1, 3), color="muted", width=0.7, dash="dashed")
    c.function(p, -1, U1, n=400)
    c.point((-1, 10), color="accent")
    c.point((0, 5), label="(0, 5)", pos="above right", size="footnotesize")
    c.label((6.0, p(6.0)), "p^*(u)", pos="above right", color="accent", size="footnotesize")
    c.label((3.2, 5 - 2 * 3.2), "t = 5 - 2u", pos="left", color="muted", size="footnotesize")
