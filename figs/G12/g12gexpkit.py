"""Helpers for the figures of G12, Chapter 2 (gexp): unit quaternions, the parts of X * Y by the recursion of the
chapter, and a Scene that draws shaded quadrilaterals and curves from back to front, by the method of figs/G8/g8lcckit.py."""

import math

import numpy as np


def qexp(a):
    """The unit quaternion of the turn with the rotation vector a."""
    a = np.asarray(a, float)
    t = np.linalg.norm(a)
    return np.concatenate([[math.cos(t / 2)], a / 2 if t == 0 else math.sin(t / 2) / t * a])


def qmul(p, q):
    return np.concatenate([[p[0] * q[0] - p[1:] @ q[1:]], p[0] * q[1:] + q[0] * p[1:] + np.cross(p[1:], q[1:])])


def qlog(q):
    """The rotation vector of length at most pi of a unit quaternion."""
    q = np.asarray(q, float) * (1 if q[0] >= 0 else -1)
    s = np.linalg.norm(q[1:])
    return 2 * q[1:] if s == 0 else 2 * math.atan2(s, q[0]) / s * q[1:]


def coth_coefficients(n):
    """b_0, ..., b_n with (z/2) coth(z/2) = sum b_k z^k: the series of cosh(z/2) divided by that of (2/z) sinh(z/2)."""
    c = [0.0 if k % 2 else 1 / (2 ** k * math.factorial(k)) for k in range(n + 1)]
    s = [0.0 if k % 2 else 1 / (2 ** k * math.factorial(k + 1)) for k in range(n + 1)]
    b = []
    for k in range(n + 1):
        b.append(c[k] - sum(b[j] * s[k - j] for j in range(k)))
    return b


def parts(x, y, n):
    """Z_1, ..., Z_n of X * Y for the cross product, with a zero in place 0."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    b, z = coth_coefficients(n), [np.zeros(3), x + y]
    t = {(0, 0): x + y}
    get = lambda j, m: t.get((j, m), np.zeros(3))
    for m in range(1, n):
        for j in range(1, m + 1):
            t[j, m] = sum(np.cross(z[k], get(j - 1, m - k)) for k in range(1, m + 1))
        z.append((np.cross(x - y, z[m]) / 2 + sum(b[j] * get(j, m) for j in range(2, m + 1, 2))) / (m + 1))
    return z


class Scene:
    """Pieces in space on one panel, drawn from back to front when draw() is called."""

    def __init__(self, ax, light=(-0.45, -0.25, 0.85)):
        self.ax = ax
        ax.P(np.zeros(3))
        self.cam = c = ax.camera
        v = light[0] * c.right + light[1] * c.eye + light[2] * c.up + 0.6 * c.eye
        self.light = v / np.linalg.norm(v)
        self.items = []

    def surface(self, x, us, vs, color, k=(0.45, 0.95)):
        """The quadrilaterals of the points x(u, v) for u in us and v in vs."""
        from mhb.figlib.tikz import tint
        p = np.array([[x(u, v) for v in vs] for u in us], float)
        for i in range(len(us) - 1):
            for j in range(len(vs) - 1):
                q = np.array([p[i, j], p[i + 1, j], p[i + 1, j + 1], p[i, j + 1]])
                n = np.cross(q[2] - q[0], q[3] - q[1])
                s = abs(n @ self.light) / np.linalg.norm(n)
                fill = tint(color, k[1] - (k[1] - k[0]) * s)
                self.items.append((float(self.cam.depth(q.mean(axis=0))), q, dict(color=fill, width=0.1, closed=True, fill=fill)))

    def curve(self, pts, bias=0.05, **style):
        pts = np.asarray(pts, float)
        for a, b in zip(pts[:-1], pts[1:]):
            self.items.append((float(self.cam.depth((a + b) / 2)) + bias, [a, b], style))

    def draw(self):
        for _, pts, style in sorted(self.items, key=lambda it: it[0]):
            self.ax.path(pts, **style)
        self.items = []
