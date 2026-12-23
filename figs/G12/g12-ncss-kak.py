"""G12, Chapter 11, fig:ncss-kak.

Polar coordinates in the hyperbolic disk: the points k exp(H) . 0 for H = diag(t, -t).

The program computes the points with matrices of SU(1, 1), checks that they lie on the circle of radius tanh t, and
that their distance from the center is 2t.
"""

import cmath
import math

from mhb.figlib import FULL, figure

TS = [0.25 * j for j in range(1, 9)]
for t in TS:
    for phi in (0.0, 0.4, 2.1):
        u = cmath.exp(1j * phi)
        a, b = u * math.cosh(t), u * math.sinh(t)       # k exp(H) in SU(1, 1): z -> (a z + b)/(b' z + a')
        z = b / a.conjugate()
        assert math.isclose(abs(z), math.tanh(t)) and math.isclose(2 * math.atanh(abs(z)), 2 * t)
        assert math.isclose(cmath.phase(z / cmath.exp(2j * phi)), 0, abs_tol=1e-9)
RAYS = 16
ALT = ("A disk with rays from the center and with circles round it. The circles come closer and closer together near the "
       "edge of the disk.")


@figure("g12-ncss-kak", size=(0.6 * FULL, 2.6), alt=ALT)
def picture(c):
    c.circle((0, 0), 1, color="ink", width=1.0)
    for j in range(RAYS):
        a = 2 * math.pi * j / RAYS
        c.path([(0, 0), (math.cos(a), math.sin(a))], color="muted", width=0.6)
    for t in TS:
        c.circle((0, 0), math.tanh(t), color="accent", width=0.9)
    c.point((0, 0), color="ink", r=2.0)
