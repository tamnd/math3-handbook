"""Shared computing for the figures of C8, Chapter 3 (no figure here): bisection, the classical Runge-Kutta method
of N4, Chapter 1, and the cycloid arc from the origin to a given point.

Depth is y, downward, as in the text. A figure draws the point (x, y) at (x, -y).
"""

import math

import numpy as np

G = 9.81


def bisect(f, a, b):
    """A zero of f between a and b, where f changes sign."""
    up = f(a) > 0
    for _ in range(200):
        m = (a + b) / 2
        if (f(m) > 0) == up:
            a = m
        else:
            b = m
    return (a + b) / 2


def rk4(f, z0, t1: float, n: int):
    """n steps of the classical Runge-Kutta method from z0 over [0, t1]; returns the n + 1 states."""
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


def cycloid_arc(a, b):
    """theta_1 and r of the arc x = r(t - sin t), y = r(1 - cos t), 0 <= t <= theta_1 < 2 pi, that ends at (a, b)."""
    lo = 1.0
    while b * (lo - math.sin(lo)) - a * (1 - math.cos(lo)) >= 0:
        lo /= 2
    t = bisect(lambda t: b * (t - math.sin(t)) - a * (1 - math.cos(t)), lo, 2 * math.pi)
    return t, b / (1 - math.cos(t))


def cycloid(r, t):
    return r * (t - math.sin(t)), 2 * r * math.sin(t / 2) ** 2


def down(p):
    return float(p[0]), -float(p[1])
