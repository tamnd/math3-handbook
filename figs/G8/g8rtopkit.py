"""Helpers for the figures of G8, Chapter 9 (rtop): the model planes, and shooting on an ellipsoid with the flow of g8svarkit.py."""

import math

import numpy as np

from g8svarkit import flow


def sn(k, t):
    r = math.sqrt(abs(k))
    return math.sin(r * t) / r if k > 0 else math.sinh(r * t) / r if k < 0 else t


def side(k, a, b, g):
    """The third side of the triangle with the sides a, b and the angle g between them in the plane of curvature k."""
    r, s = math.sqrt(abs(k)), math.sqrt(sn(k, (a - b) / 2) ** 2 + sn(k, a) * sn(k, b) * math.sin(g / 2) ** 2)
    return 2 / r * math.asin(min(1.0, r * s)) if k > 0 else 2 / r * math.asinh(r * s) if k < 0 else 2 * s


def unit(v):
    return np.asarray(v, float) / np.linalg.norm(v)


def frame(axes, p, w):
    """The unit tangent vector u of the ellipsoid at p in the direction of w, and u after a quarter turn."""
    n = unit(np.asarray(p) / np.array(axes) ** 2)
    u = unit(np.asarray(w) - (n @ w) * n)
    return u, np.cross(n, u)


def path(axes, p, v, length, n=100):
    """n + 1 points of the geodesic from p with the unit velocity v, and the last row of the flow."""
    y = flow(axes, p, [v], n, length / n)[:, 0]
    return y[:, :3], y[-1]


def shoot(axes, p, q, n=100):
    """The length and the initial velocity of the geodesic from p to q near the chord, by Newton's method."""
    d = np.asarray(q) - p
    u, _ = frame(axes, p, d)
    t = float(np.linalg.norm(d))
    for _ in range(40):
        y = path(axes, p, u, t, n)[1]
        e, v = np.asarray(q) - y[:3], y[3:6]
        side_v = frame(axes, y[:3], v)[1]
        if abs(e @ side_v) + abs(e @ v) < 1e-10 and np.linalg.norm(e) < 1e-7:
            return t, u
        turn = max(-0.5, min(0.5, float(e @ side_v) / y[6]))
        u = math.cos(turn) * u + math.sin(turn) * frame(axes, p, u)[1]
        t += max(-0.5, min(0.5, float(e @ v)))
    raise ValueError("no geodesic")
