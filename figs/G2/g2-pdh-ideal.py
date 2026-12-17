"""G2, Chapter 11, fig:pdh-ideal. The ideal triangle with the vertices -1, 1 and infinity in the half-plane.

Its sides are the vertical half-lines Re z = -1 and Re z = 1 and the semicircle |z| = 1. Its area is the integral of
dx dy / y^2 over the region, which is the integral of dx / sqrt(1 - x^2) from -1 to 1, that is pi. The program
computes the double integral numerically (the inner integral in closed form, the outer one with the substitution
x = sin t) and checks it against pi.
"""

import math

import numpy as np

from mhb.figlib import figure

# inner: integral of dy / y^2 from sqrt(1 - x^2) to infinity = 1 / sqrt(1 - x^2); with x = sin t, dx = cos t dt
t = np.linspace(-math.pi / 2, math.pi / 2, 20001)[1:-1]
x = np.sin(t)
area = np.trapezoid(np.cos(t) / np.sqrt(1 - x * x), t)
assert abs(area - math.pi) < 1e-3
H = 2.4
ARC = [(math.cos(a), math.sin(a)) for a in np.linspace(0, math.pi, 90)]
REGION = [(1, H)] + ARC + [(-1, H)]

ALT = ("The upper half-plane above a horizontal axis. A shaded region is bounded by two vertical lines through -1 "
       "and 1, which rise without end, and by the semicircle of radius 1 about 0 below. The region touches the axis "
       "only at -1 and 1.")


@figure("g2-pdh-ideal", size=(3.0, 2.0), alt=ALT)
def ideal(c):
    c.region(REGION, color="accent")
    c.segment((-2.2, 0), (2.2, 0), color="ink", width=0.9)
    c.path(ARC, color="ink", width=1.1)
    c.segment((-1, 0), (-1, H), color="ink", width=1.1)
    c.segment((1, 0), (1, H), color="ink", width=1.1)
    c.point((-1, 0), "-1", pos="below")
    c.point((1, 0), "1", pos="below")
    c.label((0, 0), "0", pos="below")
