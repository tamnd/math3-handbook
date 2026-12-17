"""Shared code for the figures of G2, Chapter 12 (no figure here): the three planes S^2, E^2 and H^2 as sets of
vectors of R^3, the Klein and Poincare models of H^2, and the reflections of a form.

A point at the distance r from the base point e3 in the direction t is sph_point, euc_point or hyp_point. A plane
picture of S^2 uses sphkit; a plane picture of E^2 or H^2 uses the chart x -> (x1 / x3, x2 / x3), in which the lines
of both planes are straight.
"""

import math

import numpy as np

E3 = np.array([0.0, 0.0, 1.0])


def J(eps):
    """The matrix diag(1, 1, eps) of the form of S^2 (eps = 1), E^2 (eps = 0) or H^2 (eps = -1)."""
    return np.diag([1.0, 1.0, float(eps)])


def lor(x, y):
    """The Lorentz form x1 y1 + x2 y2 - x3 y3."""
    return x[0] * y[0] + x[1] * y[1] - x[2] * y[2]


def point(eps, r, t):
    """The point at the distance r from e3 in the direction of the angle t (radians), in the plane of eps."""
    if eps == 1:
        a, b = math.sin(r), math.cos(r)
    elif eps == 0:
        a, b = r, 1.0
    else:
        a, b = math.sinh(r), math.cosh(r)
    return np.array([a * math.cos(t), a * math.sin(t), b])


def dist(eps, x, y):
    """The distance of two points of S^2, E^2 (as (u, 1)) or H^2."""
    if eps == 1:
        return math.acos(max(-1.0, min(1.0, float(x @ y))))
    if eps == 0:
        return float(np.linalg.norm(x[:2] / x[2] - y[:2] / y[2]))
    return math.acosh(max(1.0, -lor(x, y)))


def chart(x):
    """The affine chart x -> (x1 / x3, x2 / x3): the plane itself for E^2, the Klein model for H^2."""
    return np.array([x[0] / x[2], x[1] / x[2]])


def lift(u):
    """The point of H^2 over the point u of the Klein model."""
    u = np.asarray(u, float)
    return np.array([u[0], u[1], 1.0]) / math.sqrt(1 - u @ u)


def poincare(u):
    """The map from the Klein model to the Poincare disc."""
    u = np.asarray(u, float)
    return u / (1 + math.sqrt(1 - u @ u))


def mirror(m, eps):
    """The matrix of x -> x - 2 (m . x) / (m^T J m) J m, the reflection of section 5 in the plane m . x = 0."""
    m = np.asarray(m, float)
    Jm = J(eps) @ m
    return np.eye(3) - 2 * np.outer(Jm, m) / (m @ Jm)


def first_mirror(w):
    """The covector (*) of section 5 for the image w of e3."""
    return np.array([w[0], w[1], -(w[0] ** 2 + w[1] ** 2) / (1 + w[2])])


def chord(p, d):
    """The two points where the line through p with the direction d meets the unit circle."""
    p, d = np.asarray(p, float), np.asarray(d, float)
    a, b, c = d @ d, 2 * p @ d, p @ p - 1
    s = math.sqrt(b * b - 4 * a * c)
    return p + (-b - s) / (2 * a) * d, p + (-b + s) / (2 * a) * d


def line_in_box(m, box):
    """The segment of the line m1 u1 + m2 u2 + m3 = 0 inside the box (x0, x1, y0, y1)."""
    x0, x1, y0, y1 = box
    pts = []
    if abs(m[1]) > 1e-12:
        for x in (x0, x1):
            y = -(m[0] * x + m[2]) / m[1]
            if y0 - 1e-9 <= y <= y1 + 1e-9:
                pts.append((x, y))
    if abs(m[0]) > 1e-12:
        for y in (y0, y1):
            x = -(m[1] * y + m[2]) / m[0]
            if x0 - 1e-9 <= x <= x1 + 1e-9:
                pts.append((x, y))
    pts = sorted(set((round(a, 9), round(b, 9)) for a, b in pts))
    return pts[0], pts[-1]


def line_in_disc(m):
    """The chord of the unit disc on the line m1 u1 + m2 u2 + m3 = 0."""
    n = np.array([m[0], m[1]])
    p = -m[2] * n / (n @ n)
    return chord(p, (-n[1], n[0]))
