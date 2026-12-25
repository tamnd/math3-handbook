"""Helpers for the figures of G8, Chapter 2 (lcc).

Surfaces: a grid of points from a parametrization, and a Scene that draws shaded quadrilaterals, curves, arrows and
dots from back to front, by the method of figs/G4/g4kit.py, copied here so that the figures of G8 do not depend on
another folder. The sphere and the ellipsoid use the angle phi from the north pole and the angle theta around the axis.

Transport: a vector field s along a curve c on the surface F = 0 in R^3 is parallel exactly if s' is a multiple of the
unit normal N, so s' = -(s . N') N (Section 2.7). transport solves this equation by the method of Runge and Kutta.
"""

import math

import numpy as np


def grid(x, u0, u1, v0, v1, nu, nv):
    """The points x(u, v) on an (nu + 1) x (nv + 1) grid of [u0, u1] x [v0, v1], as an array of shape (nu+1, nv+1, 3)."""
    us, vs = np.linspace(u0, u1, nu + 1), np.linspace(v0, v1, nv + 1)
    return np.array([[np.asarray(x(u, v), float) for v in vs] for u in us])


def sphere(phi, theta, r=1.0):
    """The point of the sphere of radius r at the angle phi from the north pole and the angle theta."""
    return r * np.array([math.sin(phi) * math.cos(theta), math.sin(phi) * math.sin(theta), math.cos(phi)])


def ellipsoid(phi, theta, axes=(2.0, 1.5, 1.0)):
    """The point of the ellipsoid with the half axes `axes` at the angles phi and theta."""
    return np.array(axes) * sphere(phi, theta)


def normal(p, axes=(1.0, 1.0, 1.0)):
    """The unit normal of the ellipsoid with the half axes `axes` at the point p, pointing out."""
    n = np.asarray(p, float) / np.array(axes) ** 2
    return n / np.linalg.norm(n)


def east(theta):
    """The unit vector that points east on the sphere at the angle theta."""
    return np.array([-math.sin(theta), math.cos(theta), 0.0])


def north(phi, theta):
    """The unit tangent vector of the sphere that points at the north pole."""
    return np.array([-math.cos(phi) * math.cos(theta), -math.cos(phi) * math.sin(theta), math.sin(phi)])


def transport(N, v, t0, t1, n=2000):
    """The parallel vectors along a curve with the unit normal N(t), with the value v at t0, at n + 1 equal times."""
    h, s, out = (t1 - t0) / n, np.asarray(v, float), [np.asarray(v, float)]

    def f(t, s):
        d = (N(t + 1e-5) - N(t - 1e-5)) / 2e-5
        return -(s @ d) * N(t)

    for i in range(n):
        t = t0 + i * h
        k1 = f(t, s)
        k2 = f(t + h / 2, s + h / 2 * k1)
        k3 = f(t + h / 2, s + h / 2 * k2)
        k4 = f(t + h, s + h * k3)
        s = s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(s)
    return np.array(out)


def turn(a, b, n):
    """The signed angle from a to b in the plane orthogonal to n, positive when it is counterclockwise seen from
    the tip of n."""
    return math.atan2(np.cross(a, b) @ n, a @ b)


class Scene:
    """Pieces in space on one panel, drawn from back to front when draw() is called."""

    def __init__(self, ax, light=(-0.45, -0.25, 0.85)):
        self.ax = ax
        ax.P(np.zeros(3))
        self.cam = ax.camera
        c = self.cam
        L = light[0] * c.right + light[1] * c.eye + light[2] * c.up + 0.6 * c.eye
        self.light = L / np.linalg.norm(L)
        self.items = []

    def depth(self, p):
        return float(self.cam.depth(np.asarray(p, float)))

    def surface(self, P, color="accent", edge="muted", width=0.1, k=(0.35, 0.9), skip=None, opacity=None,
                colors=None):
        """The quadrilaterals of the grid P (shape (m, n, 3)). skip(i, j) True leaves out a face, and colors(i, j),
        when given, chooses the colour of each face. opacity below 1 lets the faces behind show through."""
        from mhb.figlib.tikz import tint
        m, n = P.shape[0] - 1, P.shape[1] - 1
        for i in range(m):
            for j in range(n):
                if skip is not None and skip(i, j):
                    continue
                q = np.array([P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]])
                nn = np.cross(q[2] - q[0], q[3] - q[1])
                ln = np.linalg.norm(nn)
                s = abs(nn @ self.light) / ln if ln > 0 else 0.5
                col = colors(i, j) if colors is not None else color
                fill = tint(col, k[1] - (k[1] - k[0]) * s)
                self.items.append((self.depth(q.mean(axis=0)), "face", (q, fill, edge, width, opacity)))

    def curve(self, pts, bias=0.03, **style):
        """A curve on or near the surface, split into pieces that take their place in the depth order."""
        pts = np.asarray(pts, float)
        for a, b in zip(pts[:-1], pts[1:]):
            self.items.append((self.depth((a + b) / 2) + bias, "path", ([a, b], style)))

    def arrow(self, p, q, bias=0.05, **style):
        p, q = np.asarray(p, float), np.asarray(q, float)
        self.items.append((max(self.depth(p), self.depth(q)) + bias, "arrow", (p, q, style)))

    def dot(self, p, r=0.03, color="ink", bias=0.06):
        """A filled dot of radius r (in the units of space) facing the eye."""
        p = np.asarray(p, float)
        ts = np.linspace(0, 2 * np.pi, 17)[:-1]
        ring = [p + r * (np.cos(t) * self.cam.right + np.sin(t) * self.cam.up) for t in ts]
        self.items.append((self.depth(p) + bias, "dot", (ring, color)))

    def draw(self):
        from mhb.figlib.tikz import tc
        for _, kind, data in sorted(self.items, key=lambda it: it[0]):
            if kind == "face":
                q, fill, edge, width, opacity = data
                self.ax.path(q, color=edge, width=width, closed=True, fill=fill, opacity=opacity)
            elif kind == "path":
                pts, style = data
                self.ax.path(pts, **style)
            elif kind == "arrow":
                p, q, style = data
                self.ax.arrow(p, q, **style)
            else:
                ring, color = data
                self.ax.path(ring, color=None, closed=True, fill=tc(color))
        self.items = []
