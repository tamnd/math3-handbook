"""Shared computing for the figures of C8, Chapter 5 (no figure here): the classical Runge-Kutta method and the fields
of the motions of the chapter. The running Kepler orbit has m = k = 1, x0 = (1, 0), v0 = (0, 1.2), E = -0.28,
M = 1.2, e = 0.44, a = 25/14 and the period 14.993321.
"""

import math

import numpy as np

A = 25 / 14
ECC = 0.44
PERIOD = 2 * math.pi * A ** 1.5


def rk4(f, z0, t1, n):
    """n steps of the classical Runge-Kutta method over [0, t1]; returns the n + 1 states."""
    h = t1 / n
    z = np.asarray(z0, float)
    out = [z]
    for _ in range(n):
        k1 = f(z)
        k2 = f(z + h / 2 * k1)
        k3 = f(z + h / 2 * k2)
        k4 = f(z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(z)
    return np.array(out)


def kepler(z):
    x, y, u, v = z
    s = -(x * x + y * y) ** -1.5
    return np.array([u, v, s * x, s * y])


def points(P):
    """The rows of an array as tuples of floats, for the drawing calls."""
    return [tuple(float(x) for x in q) for q in P]


def circle(r, n=181, c=(0.0, 0.0)):
    return [(c[0] + r * math.cos(t), c[1] + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n)]
