"""Shared computing for the figures of C8, Chapter 1 (no figure here): the planar motion in a central field, the
orbit elements of the Kepler problem and the classical Runge-Kutta method of N4, Chapter 1.

The running example of the chapter has GM = 1, m = 1, the start x0 = (1, 0) and the velocity v0 = (0, 1.2). Its
elements are E = -0.28, M = 1.2, p = M^2 = 1.44, e = 0.44, a = 25/14 and T = 2 pi a^(3/2) = 14.9933.
"""

import math

import numpy as np

GM = 1.0
X0 = (1.0, 0.0)
V0 = (0.0, 1.2)


def rk4_step(f, z, h):
    """One step of the classical Runge-Kutta method for z' = f(z)."""
    k1 = f(z)
    k2 = f(z + h / 2 * k1)
    k3 = f(z + h / 2 * k2)
    k4 = f(z + h * k3)
    return z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def rk4(f, z0, t1: float, n: int):
    """n steps from z0 over [0, t1]; returns the n + 1 states."""
    h = t1 / n
    z = np.asarray(z0, float)
    out = [z]
    for _ in range(n):
        z = rk4_step(f, z, h)
        out.append(z)
    return np.array(out)


def central(c: float = 0.0, gm: float = GM):
    """The field of the planar motion of a unit mass in U(r) = -gm/r + c/r^2: x'' = (-gm/r^3 + 2c/r^4) x."""
    def f(z):
        x, y, vx, vy = z
        r = math.hypot(x, y)
        s = -gm / r ** 3 + 2 * c / r ** 4
        return np.array([vx, vy, s * x, s * y])
    return f


def elements(x, v, gm: float = GM):
    """E, M, A, p, e, a of the Kepler motion of a unit mass through x with the velocity v (in the plane)."""
    r = math.hypot(*x)
    E = (v[0] ** 2 + v[1] ** 2) / 2 - gm / r
    M = x[0] * v[1] - x[1] * v[0]
    A = np.array([v[1] * M - gm * x[0] / r, -v[0] * M - gm * x[1] / r])
    p = M * M / gm
    e = float(np.hypot(*A)) / gm
    a = -gm / (2 * E) if E != 0 else math.inf
    return E, M, A, p, e, a


def period(a: float, gm: float = GM) -> float:
    return 2 * math.pi * a ** 1.5 / math.sqrt(gm)


def conic(p: float, e: float, th):
    """The points r = p/(1 + e cos theta) at the angles th."""
    th = np.asarray(th, float)
    r = p / (1 + e * np.cos(th))
    return np.column_stack([r * np.cos(th), r * np.sin(th)])
