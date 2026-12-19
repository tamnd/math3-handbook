"""G2, Chapter 11, fig:pdh-circles. Hyperbolic circles of radius 1 in the half-plane.

The hyperbolic circle with the centre i b and the radius r is the Euclidean circle with the centre i b cosh r and the
radius b sinh r (thm:pdh-circles). The program draws the three circles for b = 1/2, 1, 2 and r = 1, checks with the
distance formula of the half-plane that every drawn point is at the distance 1 from its centre, and checks that the
hyperbolic centre lies below the Euclidean centre.
"""

import cmath
import math

import numpy as np

from mhb.figlib import figure
from hypkit import dist_half

R = 1.0
CIRCLES = []
for b in (0.5, 1.0, 2.0):
    ec, er = 1j * b * math.cosh(R), b * math.sinh(R)
    for t in np.linspace(0, 2 * math.pi, 90, endpoint=False):
        assert abs(dist_half(1j * b, ec + er * cmath.exp(1j * t)) - R) < 1e-9
    assert b < ec.imag
    CIRCLES.append((b, ec, er))
TOP = max(ec.imag + er for _, ec, er in CIRCLES)

ALT = ("The upper half-plane above a horizontal axis. Three circles, in colour, with their Euclidean centres on the "
       "imaginary axis, a small one near the axis, a middle one and a large one, each twice the size of the one "
       "before. Dots mark the hyperbolic centres i/2, i and 2i, each lower than the middle of its circle.")


@figure("g2-pdh-circles", size=(3.0, 3.4), alt=ALT)
def circles(c):
    c.segment((-2.7, 0), (2.7, 0), color="ink", width=0.9)
    c.segment((0, 0), (0, TOP + 0.2), color="muted", width=0.5)
    for (b, ec, er), name in zip(CIRCLES, ("i/2", "i", "2i")):
        c.circle((0, ec.imag), er, color="accent", width=1.1)
        c.point((0, b))
    # The circles cross near the labels, so the labels get a halo.
    for (b, ec, er), name in zip(CIRCLES, ("i/2", "i", "2i")):
        c.label((0, b), name, pos="right", size="footnotesize", halo=True)
    c.point((0, 0), "0", pos="below")
