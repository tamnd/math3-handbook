"""Helpers for the figures of G12, Chapter 1 (gliea): rotations of space, and a Scene that draws shaded quadrilaterals
and curves from back to front, by the method of figs/G8/g8lcckit.py, copied here so that the figures of G12 do not
depend on another folder."""

import math

import numpy as np


def rot(axis, t):
    """The rotation of R^3 by the angle t about the vector axis, by the formula of Rodrigues."""
    u = np.asarray(axis, float)
    u = u / np.linalg.norm(u)
    k = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    return np.eye(3) + math.sin(t) * k + (1 - math.cos(t)) * k @ k


def four_turns(t):
    """The turns by t about x, by t about y, by -t about x and by -t about y, with the first turn on the right."""
    x, y = (1, 0, 0), (0, 1, 0)
    return rot(y, -t) @ rot(x, -t) @ rot(y, t) @ rot(x, t)


def angle(m):
    """The angle of a rotation of R^3, from 0 to pi."""
    return math.acos(max(-1.0, min(1.0, (np.trace(m) - 1) / 2)))


class Scene:
    """Pieces in space on one panel, drawn from back to front when draw() is called."""

    def __init__(self, ax, light=(-0.45, -0.25, 0.85)):
        self.ax = ax
        ax.P(np.zeros(3))
        self.cam = c = ax.camera
        v = light[0] * c.right + light[1] * c.eye + light[2] * c.up + 0.6 * c.eye
        self.light = v / np.linalg.norm(v)
        self.items = []

    def surface(self, x, us, vs, color, k=(0.4, 0.9), opacity=None):
        """The quadrilaterals of the points x(u, v) for u in us and v in vs."""
        from mhb.figlib.tikz import tint
        p = np.array([[x(u, v) for v in vs] for u in us], float)
        for i in range(len(us) - 1):
            for j in range(len(vs) - 1):
                q = np.array([p[i, j], p[i + 1, j], p[i + 1, j + 1], p[i, j + 1]])
                n = np.cross(q[2] - q[0], q[3] - q[1])
                ln = np.linalg.norm(n)
                s = abs(n @ self.light) / ln if ln > 0 else 0.5
                fill = tint(color, k[1] - (k[1] - k[0]) * s)
                self.items.append((float(self.cam.depth(q.mean(axis=0))), q,
                                   dict(color="muted", width=0.08, closed=True, fill=fill, opacity=opacity)))

    def curve(self, pts, bias=0.05, **style):
        pts = np.asarray(pts, float)
        for a, b in zip(pts[:-1], pts[1:]):
            self.items.append((float(self.cam.depth((a + b) / 2)) + bias, [a, b], style))

    def draw(self):
        for _, pts, style in sorted(self.items, key=lambda it: it[0]):
            self.ax.path(pts, **style)
        self.items = []
