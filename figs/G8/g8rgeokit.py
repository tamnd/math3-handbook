"""Helpers for the figures of G8, Chapter 3 (rgeo). The Scene and the parametrizations come from g8lcckit.

A curve on the surface F = 0 in R^3 is a geodesic exactly if its acceleration is normal to the surface (Section 3.1).
Differentiate F(c(t)) = 0 twice: grad F . c'' + Hess F(c', c') = 0. So c'' = -(Hess F(c', c')/|grad F|^2) grad F, and
geodesic solves this equation by the method of Runge and Kutta. It uses no coordinates and no Christoffel symbols, so
it is a check of the package examples/G8/geodesics.
"""

import numpy as np


class Quadric:
    """The ellipsoid with the half axes `axes`, as F = 0 with F = x^2/a^2 + y^2/b^2 + z^2/c^2 - 1."""

    def __init__(self, axes=(2.0, 1.5, 1.0)):
        self.w = 2 / np.array(axes) ** 2

    def grad(self, p):
        return self.w * p

    def hess(self, p, v):
        return float(np.sum(self.w * v * v))


class Graph:
    """The graph z = h(x, y), as F = z - h. The functions dh and ddh give (h_x, h_y) and (h_xx, h_xy, h_yy)."""

    def __init__(self, dh, ddh):
        self.dh, self.ddh = dh, ddh

    def grad(self, p):
        a, b = self.dh(p[0], p[1])
        return np.array([-a, -b, 1.0])

    def hess(self, p, v):
        a, b, c = self.ddh(p[0], p[1])
        return -(a * v[0] ** 2 + 2 * b * v[0] * v[1] + c * v[1] ** 2)


def acceleration(S, p, v):
    """The second derivative of the geodesic of the surface S with the point p and the velocity v."""
    g = S.grad(p)
    return -S.hess(p, v) / (g @ g) * g


def geodesic(S, p, v, T, n=400):
    """The points and the velocities of the geodesic from p with the velocity v at n + 1 equal times in [0, T]."""
    h, p, v = T / n, np.asarray(p, float), np.asarray(v, float)
    P, V = [p], [v]
    for _ in range(n):
        a1 = acceleration(S, p, v)
        v2 = v + h / 2 * a1
        a2 = acceleration(S, p + h / 2 * v, v2)
        v3 = v + h / 2 * a2
        a3 = acceleration(S, p + h / 2 * v2, v3)
        v4 = v + h * a3
        a4 = acceleration(S, p + h * v3, v4)
        p = p + h / 6 * (v + 2 * v2 + 2 * v3 + v4)
        v = v + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        P.append(p)
        V.append(v)
    return np.array(P), np.array(V)


def frame(S, p, first):
    """An orthonormal basis (e1, e2) of the tangent plane at p, with e1 along the tangent part of `first`, and
    e1 x e2 the unit normal along grad F."""
    N = S.grad(p)
    N = N / np.linalg.norm(N)
    e1 = np.asarray(first, float)
    e1 = e1 - (e1 @ N) * N
    e1 = e1 / np.linalg.norm(e1)
    return e1, np.cross(N, e1)


def parts(cam, pts, inside, far=9.0, n=900):
    """The curve pts on the surface of a solid, cut into pieces (seen, points). A piece is seen when the line from it
    to the eye does not meet the solid. inside takes an array of points and says which of them are in the solid."""
    pts, line = np.asarray(pts, float), np.linspace(0.02, far, n)[:, None] * np.asarray(cam.eye, float)
    out = []
    for p, q in zip(pts[:-1], pts[1:]):
        seen = not bool(np.any(inside((p + q) / 2 + line)))
        if out and out[-1][0] == seen:
            out[-1][1].append(q)
        else:
            out.append((seen, [p, q]))
    return out


def fan(S, p, e1, e2, n, T, steps=300):
    """The geodesics of unit speed from p in n equal directions, each one as its points and its velocities."""
    return [geodesic(S, p, np.cos(a) * e1 + np.sin(a) * e2, T, steps) for a in 2 * np.pi * np.arange(n) / n]
