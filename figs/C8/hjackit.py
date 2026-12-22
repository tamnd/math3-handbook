"""Shared computing for the figures of C8, Chapter 9 (no figure here): the solution S = 0.8 x - (1.36 - 2y)^(3/2)/3 of
the Hamilton-Jacobi equation for a unit mass in U = y with E = 1, its levels and its rays, and a Runge-Kutta run of a
planar motion.
"""

import math

import numpy as np
from nwtnkit import rk4

P1 = 0.8
TOP = 0.68


def s_value(x, y):
    return P1 * x - (1.36 - 2 * y) ** 1.5 / 3


def front(level: float, y0: float, y1: float, n: int = 60):
    """The level S = level for y0 <= y <= y1, as points."""
    return [((level + (1.36 - 2 * y) ** 1.5 / 3) / P1, float(y)) for y in np.linspace(y0, y1, n)]


def ray(xt: float, s0: float, s1: float, n: int = 40):
    """The motion that turns back at (xt, TOP), at the times -s0 to -s1 before the turn."""
    return [(xt - P1 * s, TOP - s * s / 2) for s in np.linspace(s0, s1, n)]


def motion(force, x, v, t1: float, n: int):
    """The states (x, y, x', y') of a unit mass in the plane, by n Runge-Kutta steps."""
    def f(z):
        return np.array([z[2], z[3], *force(z[0], z[1])])
    return rk4(f, [*x, *v], t1, n)


def spread(a) -> float:
    return float(np.max(np.abs(np.asarray(a) - a[0])))


def grad_check():
    h = 1e-5
    for x, y in ((0.3, 0.2), (1.0, -0.4)):
        gx = (s_value(x + h, y) - s_value(x - h, y)) / (2 * h)
        gy = (s_value(x, y + h) - s_value(x, y - h)) / (2 * h)
        assert abs(gx * gx + gy * gy - 2 * (1 - y)) < 1e-8 and math.isclose(gx, P1, abs_tol=1e-9)
        assert abs(gy - math.sqrt(1.36 - 2 * y)) < 1e-8


grad_check()
