"""Helpers for the figures of G8 Riemannian Geometry, Chapter 1.

Surfaces: a grid of points from a parametrization, and a Scene that draws shaded quadrilaterals of a surface, curves,
arrows and dots in one depth order (the painter's method: from back to front by the depth of each piece). This is the
method of figs/G4/g4kit.py, copied here so that the figures of G8 do not depend on another folder.

The Hopf map and the stereographic projection of S^3. The hyperbolic plane in its three models: sheet is the inverse
of the projection from (0, 0, -1), and kappa is the inversion between the disc and the half-plane.
"""

import math

import numpy as np


def grid(x, u0, u1, v0, v1, nu, nv):
    """The points x(u, v) on an (nu + 1) x (nv + 1) grid of [u0, u1] x [v0, v1], as an array of shape (nu+1, nv+1, 3)."""
    us, vs = np.linspace(u0, u1, nu + 1), np.linspace(v0, v1, nv + 1)
    return np.array([[np.asarray(x(u, v), float) for v in vs] for u in us])


def sphere(u, v, r=1.0):
    """The point of longitude u and latitude v on the sphere of radius r."""
    return r * np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def torus(u, v, a=2.0, b=0.75):
    """The point of the torus of revolution with the radii a > b at the angles u (around the axis) and v (around
    the tube)."""
    return np.array([(a + b * math.cos(v)) * math.cos(u), (a + b * math.cos(v)) * math.sin(u), b * math.sin(v)])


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
        when given, chooses the colour of each face, or a pair (colour, share of white). opacity below 1 lets the faces behind show through."""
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
                fill = tint(*col) if isinstance(col, tuple) else tint(col, k[1] - (k[1] - k[0]) * s)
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


def hopf(z1, z2):
    """The Hopf map S^3 -> S^2: (2 z1 conj(z2), |z1|^2 - |z2|^2) as a point of R^3."""
    w = 2 * z1 * np.conj(z2)
    return np.array([w.real, w.imag, abs(z1) ** 2 - abs(z2) ** 2])


def hopf_point(q):
    """A point (z1, z2) of S^3 with hopf(z1, z2) = q, for q on S^2."""
    w = complex(q[0], q[1])
    if q[2] > -0.5:
        z1 = math.sqrt((1 + q[2]) / 2)
        return complex(z1), np.conj(w) / (2 * z1)
    z2 = math.sqrt((1 - q[2]) / 2)
    return w / (2 * z2), complex(z2)


def stereo_s3(z1, z2):
    """The stereographic projection of S^3 from (0, 0, 0, 1) to R^3: (x1, x2, x3) / (1 - x4), with
    z1 = x1 + i x2 and z2 = x3 + i x4."""
    return np.array([z1.real, z1.imag, z2.real]) / (1 - z2.imag)


def sheet(p):
    """The point (2p, 1 + |p|^2)/(1 - |p|^2) of the hyperboloid over the point p of the unit disc."""
    p = np.asarray(p, float)
    s = p @ p
    return np.array([2 * p[0], 2 * p[1], 1 + s]) / (1 - s)


def kappa(p):
    """The map -e + 2(p + e)/|p + e|^2 with e = (0, 1), its own inverse, between the unit disc and the half-plane."""
    q = np.asarray(p, float) + np.array([0.0, 1.0])
    return 2 * q / (q @ q) - np.array([0.0, 1.0])
