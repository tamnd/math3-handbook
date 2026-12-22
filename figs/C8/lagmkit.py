"""Shared computing for the figures of C8, Chapter 2 (no figure here).

Motions: the classical Runge-Kutta method of N4, Chapter 1, the double pendulum with equal masses and equal rods in
the units m l^2 = 1 and g/l = 1 (alg:lagm-double-pendulum), and the spherical pendulum as a point of the unit sphere.
Surfaces: grid, sphere, torus, tangent_frame, patch and the depth-sorted Scene of figs/G4/g4kit.py, copied here so
that the figures of C8 do not depend on another folder.
"""

import math

import numpy as np

START = (2.5, 2.0, 0.0, 0.0)


def rk4_step(f, z, h):
    """One step of the classical Runge-Kutta method for z' = f(z)."""
    k1 = f(z)
    k2 = f(z + h / 2 * k1)
    k3 = f(z + h / 2 * k2)
    k4 = f(z + h * k3)
    return z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def rk4(f, z0, h, n):
    """n steps of length h from z0; returns the n + 1 states."""
    z = np.asarray(z0, float)
    out = [z]
    for _ in range(n):
        z = rk4_step(f, z, h)
        out.append(z)
    return np.array(out)


def double(z):
    """The field of the double pendulum in (theta1, theta2, v1, v2)."""
    a, b, u, v = z
    s, c = math.sin(a - b), math.cos(a - b)
    r1 = -s * v * v - 2 * math.sin(a)
    r2 = s * u * u - math.sin(b)
    d = 2 - c * c
    return np.array([u, v, (r1 - c * r2) / d, (2 * r2 - c * r1) / d])


def double_energy(z):
    """The energy T + U of the double pendulum, for one state or an array of states."""
    a, b, u, v = np.moveaxis(np.asarray(z, float), -1, 0)
    return u * u + v * v / 2 + u * v * np.cos(a - b) - 2 * np.cos(a) - np.cos(b)


def spherical(z):
    """The field of the spherical pendulum with m = g = l = 1 in (x, x'), with x'' = -e + R, e = (0, 0, 1)."""
    x, v = z[:3], z[3:]
    return np.concatenate([v, np.array([0.0, 0.0, -1.0]) + tension(x, v)])


def tension(x, v):
    """The constraint force of the spherical pendulum by eq:lagm-multiplier-system: 4 |x|^2 lam = -2 |v|^2 + 2 x3."""
    lam = (-2 * v @ v + 2 * x[2]) / (4 * x @ x)
    return 2 * lam * x


def grid(x, u0, u1, v0, v1, nu, nv):
    """The points x(u, v) on an (nu + 1) x (nv + 1) grid of [u0, u1] x [v0, v1], of shape (nu+1, nv+1, 3)."""
    us, vs = np.linspace(u0, u1, nu + 1), np.linspace(v0, v1, nv + 1)
    return np.array([[np.asarray(x(u, v), float) for v in vs] for u in us])


def sphere(u, v, r=1.0):
    """The point of longitude u and latitude v on the sphere of radius r."""
    return r * np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def torus(u, v, a=2.0, b=0.75):
    """The point of the torus of revolution with the radii a > b at the angles u (around the axis) and v (around
    the tube)."""
    return np.array([(a + b * math.cos(v)) * math.cos(u), (a + b * math.cos(v)) * math.sin(u), b * math.sin(v)])


def tangent_frame(p):
    """An orthonormal basis (e1, e2) of the plane orthogonal to the unit vector p, with e1 pointing east (along
    the parallel) and e2 = p x e1 pointing north, away from the poles."""
    p = np.asarray(p, float)
    e1 = np.cross([0.0, 0.0, 1.0], p)
    if np.linalg.norm(e1) < 1e-9:
        e1 = np.array([1.0, 0.0, 0.0])
    e1 /= np.linalg.norm(e1)
    return e1, np.cross(p, e1)


def patch(c, e1, e2, r, n=4):
    """A grid of the square c + s e1 + t e2 with |s|, |t| <= r, of shape (n + 1, n + 1, 3), for Scene.surface."""
    c, e1, e2 = (np.asarray(x, float) for x in (c, e1, e2))
    ts = np.linspace(-r, r, n + 1)
    return np.array([[c + s * e1 + t * e2 for t in ts] for s in ts])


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
