"""S7, Chapter 3, fig:shp-polygon-or-not. Six shapes for the test of Section 1. A (a five sided shape), C (an arrow with
seven sides) and E (a triangle) are polygons. B is not closed, D has a curved side and F has two sides that
cross each other, so they are not polygons.

Method: each shape sits in a cell 2.2 wide; asserts check that the sides of C do not cross and that the two sides of
F do cross.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

STEP = 2.25
A = [(0.2, 0.2), (1.6, 0.1), (1.9, 1.0), (1.0, 1.6), (0.1, 1.1)]
B = [(1.0, 0.35), (1.9, 0.15), (1.6, 1.5), (0.4, 1.5), (0.15, 0.4)]
C = [(0.1, 0.55), (1.0, 0.55), (1.0, 0.1), (1.9, 0.8), (1.0, 1.5), (1.0, 1.05), (0.1, 1.05)]
D = [(0.4, 0.1), (1.0, 0.1)] + [polar((1.0, 0.8), 0.7, -90 + 180 * k / 24) for k in range(1, 25)] + [(0.4, 1.5)]
E = [(0.2, 0.15), (1.9, 0.35), (0.7, 1.55)]
F = [(0.2, 0.15), (1.8, 1.5), (1.8, 0.15), (0.2, 1.5)]


def crosses(p, q, r, s):
    """Whether the segments pq and rs cross at a point inside both."""
    def turn(a, b, x):
        return (b[0] - a[0]) * (x[1] - a[1]) - (b[1] - a[1]) * (x[0] - a[0])
    return turn(p, q, r) * turn(p, q, s) < 0 and turn(r, s, p) * turn(r, s, q) < 0


assert not any(crosses(C[i], C[(i + 1) % 7], C[j], C[(j + 1) % 7]) for i in range(7) for j in range(7))
assert crosses(F[0], F[1], F[2], F[3])


def at(pts, k):
    return [(x + STEP * k, y) for x, y in pts]


@figure("s7-shp-polygon-or-not", size=(FULL, 1.25), alt="Six shapes lettered A to F. A has five straight sides. B is open: its two ends do not meet. C is an arrow with seven straight sides. D has a curved side. E is a triangle. F is made of four straight sides, and two of them cross.")
def shp_polygon_or_not(c):
    kid(c, "normalsize")
    c.polygon(at(A, 0), fill=LIGHT, color="ink", width=LINE)
    c.path(at(B, 1), color="ink", width=LINE)
    c.polygon(at(C, 2), fill=LIGHT, color="ink", width=LINE)
    c.polygon(at(D, 3), fill="white", color="ink", width=LINE)
    c.polygon(at(E, 4), fill=LIGHT, color="ink", width=LINE)
    c.polygon(at(F, 5), fill="white", color="ink", width=LINE)
    for k, name in enumerate("ABCDEF"):
        c.text((STEP * k + 1.0, -0.3), name, size="normalsize")
