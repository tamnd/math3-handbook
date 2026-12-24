"""N2, Chapter 10, fig:mult-region-type-1.

A region D between two graphs: the points (x, y) with 0.3 <= x <= 2.2 and g(x) <= y <= h(x), where
g(x) = x^2/4 and h(x) = 1.3 + 0.5 sin(1.4x). The vertical segment at x = 1.2 runs from g(1.2) = 0.36 to
h(1.2) = 1.797; the inner integral of Fubini's theorem for regions integrates along it.

The method: the program checks that g < h on [0.3, 2.2], so the region is well defined.
"""

import math

import numpy as np

from mhb.figlib import figure


def g(x):
    return x * x / 4


def h(x):
    return 1.3 + 0.5 * math.sin(1.4 * x)


A, B, X0 = 0.3, 2.2, 1.2
assert all(g(x) < h(x) for x in np.linspace(A, B, 1001))
XS = np.linspace(A, B, 80)
ALT = ("A shaded region in the plane bounded on the left by the line x = a, on the right by x = b, below by the "
       "rising curve y = g(x) and above by the arched curve y = h(x). A vertical segment at one x crosses the region "
       "from the lower curve to the upper curve.")


@figure("n2-region-type-1", size=(2.6, 2.3), alt=ALT)
def region(c):
    c.axes(0, 2.5, 0, 2.0, xticks=[A, X0, B], xticklabels=["a", "x", "b"], yticks=())
    pts = [(x, g(x)) for x in XS] + [(x, h(x)) for x in XS[::-1]]
    c.region(pts, color="accent", k=0.85)
    c.path([(x, g(x)) for x in XS], color="ink", width=0.9)
    c.path([(x, h(x)) for x in XS], color="ink", width=0.9)
    c.segment((A, g(A)), (A, h(A)), color="ink", width=0.6)
    c.segment((B, g(B)), (B, h(B)), color="ink", width=0.6)
    c.segment((X0, g(X0)), (X0, h(X0)), color="accent", width=1.0)
    c.point((X0, g(X0)), color="accent")
    c.point((X0, h(X0)), color="accent")
    c.label((1.75, g(1.75)), "y = g(x)", pos="below right", size="small")
    c.label((0.75, h(0.75)), "y = h(x)", pos="above", size="small")
    c.label((1.65, 1.0), "D", pos="center", size="small")
