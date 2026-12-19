"""G2, Chapter 11, fig:pdh-projection. The projection of the hyperboloid onto the disc, in the section x2 = 0.

The section of H^2 is the branch x3 = sqrt(1 + x1^2). The segment from S = (0, 0, -1) to the point
x = (sinh t, 0, cosh t) meets the plane x3 = 0 at sigma(x) = sinh t / (1 + cosh t) = tanh(t/2). The asymptotes
x3 = |x1| are parallel to the segments from S to the points +-1 of the unit circle. The program checks sigma against
hypkit.from_hyperboloid and its inverse, and that the image of the branch stays inside (-1, 1).
"""

import math

import numpy as np

from mhb.figlib import figure
from hypkit import from_hyperboloid, to_hyperboloid

T = 1.1
X = np.array([math.sinh(T), 0.0, math.cosh(T)])
SX = from_hyperboloid(X)
assert abs(SX - math.tanh(T / 2)) < 1e-12
assert np.allclose(to_hyperboloid(SX), X)
assert abs(SX.real * (1 + X[2]) - X[0]) < 1e-12  # S, sigma(x) and x lie on one line
E = 2.3
BRANCH = [(math.sinh(t), math.cosh(t)) for t in np.linspace(-math.asinh(E), math.asinh(E), 120)]
assert all(abs(from_hyperboloid(np.array([a, 0, b]))) < 1 for a, b in BRANCH)

ALT = ("A hyperbola opening upward, the section of the hyperboloid, with its two dashed asymptotes through the origin. "
       "A horizontal line is the plane x3 = 0, and its part from -1 to 1, in colour, is a diameter of the disc. A "
       "segment from the point (0, 0, -1) below goes up to a point x of the hyperbola and crosses the horizontal line "
       "at sigma(x), between 0 and 1. Two dashed segments from (0, 0, -1) to -1 and 1 are parallel to the asymptotes.")


@figure("g2-pdh-projection", size=(3.3, 2.6), alt=ALT)
def projection(c):
    c.segment((-E - 0.2, 0), (E + 0.2, 0), color="muted", width=0.6)
    c.segment((-1, 0), (1, 0), color="accent", width=1.4)
    c.path(BRANCH, color="ink", width=1.1)
    for s in (-1, 1):
        c.helper((0, 0), (s * E, E))
        c.helper((0, -1), (s, 0))
    c.segment((0, -1), (X[0], X[2]), color="ink", width=0.7)
    c.point((0, -1), "(0, 0, -1)", pos="right")
    c.point((X[0], X[2]), "x", pos="right")
    c.point((SX.real, 0))
    c.label((SX.real, 0), r"\sigma(x)", pos="below right", halo=True)  # a dashed line runs under the label
    c.point((-1, 0), "-1", pos="below left")
    c.point((1, 0), "1", pos="below right")
    c.label((E + 0.2, 0), "x_3 = 0", pos="above left", size="footnotesize")
    c.label((-1.6, math.cosh(math.asinh(1.6))), r"\mathbf{H}^2", pos="above right")
