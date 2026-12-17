"""Helpers for the figures of G4 Manifolds.

Surfaces: a grid of points from a parametrization, partial derivatives by central differences, and a Scene that draws
shaded quadrilaterals of a surface, curves on it, arrows and dots in one depth order (the painter's method: from back
to front by the depth of each piece, with the shade of a face from the angle between its normal and a light). This is
the method of figs/G3/g3kit.py, copied here so that the figures of G4 do not depend on another folder.

Charts: the stereographic charts of the unit sphere and their inverses, and the transition map u -> u/|u|^2 between
them, the closed forms that examples/G4/atlas checks (alg:smf-transition). Tangent planes: an orthonormal frame of
the plane orthogonal to a point of the sphere and a square patch of it. Rotations: the formula of Rodrigues for
the rotation by the angle t about the unit axis n (alg:smf-axis-angle).
"""

import math

import numpy as np


def grid(x, u0, u1, v0, v1, nu, nv):
    """The points x(u, v) on an (nu + 1) x (nv + 1) grid of [u0, u1] x [v0, v1], as an array of shape (nu+1, nv+1, 3)."""
    us, vs = np.linspace(u0, u1, nu + 1), np.linspace(v0, v1, nv + 1)
    return np.array([[np.asarray(x(u, v), float) for v in vs] for u in us])


def partials(x, u, v, h=1e-5):
    """The partial derivatives x_u and x_v by central differences."""
    xu = (np.asarray(x(u + h, v), float) - np.asarray(x(u - h, v), float)) / (2 * h)
    xv = (np.asarray(x(u, v + h), float) - np.asarray(x(u, v - h), float)) / (2 * h)
    return xu, xv


def sphere(u, v, r=1.0):
    """The point of longitude u and latitude v on the sphere of radius r."""
    return r * np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def torus(u, v, a=2.0, b=0.75):
    """The point of the torus of revolution with the radii a > b at the angles u (around the axis) and v (around
    the tube)."""
    return np.array([(a + b * math.cos(v)) * math.cos(u), (a + b * math.cos(v)) * math.sin(u), b * math.sin(v)])


def stereo_north(p):
    """The stereographic chart from the north pole: (x, y, z) -> (x, y)/(1 - z)."""
    x, y, z = p
    return np.array([x, y]) / (1 - z)


def stereo_north_inv(u):
    """The inverse of stereo_north: u -> (2u, |u|^2 - 1)/(|u|^2 + 1)."""
    u = np.asarray(u, float)
    s = u @ u
    return np.array([2 * u[0], 2 * u[1], s - 1]) / (s + 1)


def stereo_south(p):
    """The stereographic chart from the south pole: (x, y, z) -> (x, y)/(1 + z)."""
    x, y, z = p
    return np.array([x, y]) / (1 + z)


def inversion(u):
    """The transition map of the two stereographic charts, u -> u/|u|^2."""
    u = np.asarray(u, float)
    return u / (u @ u)


def hat(w):
    """The skew matrix of w, with hat(w) v = w x v."""
    a, b, c = w
    return np.array([[0, -c, b], [c, 0, -a], [-b, a, 0]], float)


def rotation(n, t):
    """The rotation by the angle t about the unit vector n, I + sin t K + (1 - cos t) K^2 with K = hat(n)."""
    K = hat(np.asarray(n, float) / np.linalg.norm(n))
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K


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


def hopf_fibre(q, n=241, t0=0.0, t1=2 * math.pi):
    """The fibre e^{it} (z1, z2) of the Hopf map over q, for t in [t0, t1], projected to R^3 by stereo_s3."""
    z1, z2 = hopf_point(q)
    return np.array([stereo_s3(np.exp(1j * t) * z1, np.exp(1j * t) * z2) for t in np.linspace(t0, t1, n)])


def linking(a, b):
    """The Gauss linking integral of two closed polygons a and b in R^3 (the last point equal to the first)."""
    total = 0.0
    da, db = np.diff(a, axis=0), np.diff(b, axis=0)
    ma, mb = (a[:-1] + a[1:]) / 2, (b[:-1] + b[1:]) / 2
    for p, dp in zip(ma, da):
        r = p - mb
        total += float(np.sum(np.einsum("ij,ij->i", np.cross(dp, db), r) / np.linalg.norm(r, axis=1) ** 3))
    return total / (4 * math.pi)
