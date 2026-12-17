"""Shared computing for the figures of N4, Chapter 12 (no figure here): the van der Pol field, the return map to a
half-line through the origin as alg:pbt-poincare-map computes it (RK4 steps until the side changes in the direction
of the start, then the secant method on the size of the last step), and the limit cycle as a fixed point of that map.

A field is a function f(p) of a point p = (x, y) that returns an array of two numbers, as in phplkit.
"""

import numpy as np
from phplkit import solve, step


def vdp(mu: float):
    """The van der Pol field x' = y, y' = -x + mu (1 - x^2) y."""
    return lambda p: np.array([p[1], -p[0] + mu * (1 - p[0] ** 2) * p[1]])


def lienard(mu: float):
    """The van der Pol field in the Lienard plane: x' = y - mu (x^3/3 - x), y' = -x."""
    return lambda p: np.array([p[1] - mu * (p[0] ** 3 / 3 - p[0]), -p[0]])


def ret(f, p, v, s: float, h: float, nmax: int = 200000):
    """alg:pbt-poincare-map on the line p + s v: the parameter of the next crossing in the direction of the start,
    the time, and the states of the steps up to the crossing."""
    p, v = np.asarray(p, float), np.asarray(v, float)
    n = np.array([-v[1], v[0]])
    x = p + s * v
    sig = np.sign(n @ f(x))
    assert sig != 0
    pts, t = [x], 0.0
    for _ in range(nmax):
        y = step(f, x, h)
        g0, g1 = sig * (n @ (x - p)), sig * (n @ (y - p))
        if g0 < 0 <= g1:
            a, b, ga, gb, z = 0.0, h, g0, g1, y
            for _ in range(50):
                if abs(gb) < 1e-14:
                    break
                th = b - gb * (b - a) / (gb - ga)
                z = step(f, x, th)
                a, ga, b, gb = b, gb, th, sig * (n @ (z - p))
            pts.append(z)
            return float(v @ (z - p) / (v @ v)), t + b, np.array(pts)
        x, t = y, t + h
        pts.append(x)
    raise RuntimeError("no return")


def cycle(f, p, v, s0: float, s1: float, h: float):
    """A fixed point of the return map by the secant method: the parameter, the period and the closed polyline."""
    g0 = ret(f, p, v, s0, h)[0] - s0
    for _ in range(60):
        r, T, pts = ret(f, p, v, s1, h)
        g1 = r - s1
        if abs(g1) < 1e-11:
            return s1, T, pts
        s0, s1, g0 = s1, s1 - g1 * (s1 - s0) / (g1 - g0), g1
    raise RuntimeError("no cycle")


def crossings(f, p, v, s: float, h: float, k: int):
    """The parameters of k successive returns from s, and the whole polyline."""
    out, pts = [s], [np.asarray(p, float) + s * np.asarray(v, float)]
    for _ in range(k):
        s, _, q = ret(f, p, v, s, h)
        out.append(s)
        pts.extend(q[1:])
    return out, np.array(pts)


__all__ = ["vdp", "lienard", "ret", "cycle", "crossings", "solve"]
