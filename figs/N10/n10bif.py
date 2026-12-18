"""Shared numerics for the figures of N10, Chapter 5 (no figure here): the classical Runge-Kutta method for planar
fields, crossings of a line, and the branches of the standard bifurcation diagrams.

The figures check the numbers they show against exact values where there are any, and against the Runge-Kutta
solutions otherwise.
"""

import math


def rk4(F, p, h, n):
    """n steps of the classical Runge-Kutta method of step h for p' = F(p) in the plane; the list of points."""
    out = [p]
    for _ in range(n):
        x, y = p
        k1 = F(p)
        k2 = F((x + h / 2 * k1[0], y + h / 2 * k1[1]))
        k3 = F((x + h / 2 * k2[0], y + h / 2 * k2[1]))
        k4 = F((x + h * k3[0], y + h * k3[1]))
        p = (x + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), y + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))
        out.append(p)
    return out


def down_crossings(pts):
    """The x at which the polygon pts crosses y = 0 from y > 0 to y <= 0, by linear interpolation."""
    xs = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        if b > 0 >= d:
            xs.append(a + (c - a) * b / (b - d))
    return xs


def clip(pts, x0, x1, y0, y1):
    """The pieces of the polygon pts inside the window [x0, x1] x [y0, y1]."""
    out, cur = [], []
    for p in pts:
        if x0 <= p[0] <= x1 and y0 <= p[1] <= y1:
            cur.append(p)
        else:
            if len(cur) > 1:
                out.append(cur)
            cur = []
    if len(cur) > 1:
        out.append(cur)
    return out


def sample(f, a, b, n=200):
    """The points (t, f(t)) for n + 1 equally spaced t in [a, b]."""
    return [(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]


def logistic_two_cycle(mu):
    """The two points of the 2-cycle of x -> mu x (1 - x) for mu > 3."""
    s = math.sqrt((mu + 1) * (mu - 3))
    return ((mu + 1 - s) / (2 * mu), (mu + 1 + s) / (2 * mu))
