"""Helpers for the figures of C8, Chapter 10: surfaces of revolution seen obliquely.

A torus is given by a closed convex profile, points (rho, z) in counterclockwise order with rho > 0, that turns about the
vertical axis. The view is a parallel projection. A point of the surface is hidden if the ray from it to the eye meets
the solid torus again; the program tests this by points on the ray.
"""

import math

import numpy as np

from mhb.figlib import style


class Torus:
    def __init__(self, profile, az=-52.0, el=38.0):
        self.prof = np.asarray(profile, dtype=float)
        a, e = math.radians(az), math.radians(el)
        self.eye = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
        self.right = np.array([-math.sin(a), math.cos(a), 0.0])
        self.up = np.array([-math.sin(e) * math.cos(a), -math.sin(e) * math.sin(a), math.cos(e)])
        self.d = np.roll(self.prof, -1, axis=0) - self.prof
        self.size = np.ptp(self.prof[:, 0]) + np.ptp(self.prof[:, 1])
        self.reach = 2.2 * self.prof[:, 0].max() + 2 * np.ptp(self.prof[:, 1])

    def at(self, s, u):
        """The point of the profile parameter s (modulo 1) turned by the angle u."""
        n = len(self.prof)
        x = (s % 1.0) * n
        i = int(x) % n
        r, z = self.prof[i] + (x - int(x)) * self.d[i]
        return np.array([r * math.cos(u), r * math.sin(u), z])

    def view(self, p):
        return float(p @ self.right), float(p @ self.up)

    def inside(self, pts):
        r, z = np.hypot(pts[:, 0], pts[:, 1]), pts[:, 2]
        cr = self.d[:, 0][:, None] * (z - self.prof[:, 1][:, None]) - self.d[:, 1][:, None] * (r - self.prof[:, 0][:, None])
        return (cr > 1e-9).all(axis=0)

    def visible(self, p):
        t = np.concatenate([np.linspace(0.012, 0.2, 24) * self.size, np.linspace(0.02, 1, 260) * self.reach])
        return not self.inside(p + t[:, None] * self.eye).any()

    def runs(self, pts):
        """The curve cut into pieces (visible, points)."""
        vis = [self.visible(p) for p in pts]
        out, i = [], 0
        while i < len(pts):
            j = i
            while j + 1 < len(pts) and vis[j + 1] == vis[i]:
                j += 1
            out.append((vis[i], pts[i:min(j + 2, len(pts))]))
            i = j + 1
        return out

    def draw(self, c, pts, color="accent", width=style.CURVE, back="dashed", least=4):
        for vis, run in self.runs(pts):
            if len(run) < least:
                continue
            q = [self.view(p) for p in run]
            if vis:
                c.path(q, color=color, width=width)
            elif back:
                c.path(q, color=color, width=0.6 * width, dash=back)

    def outline(self, c, color="ink", width=style.VECTOR, n=721):
        """The visible part of the contour, where the normal is orthogonal to the direction to the eye."""
        two = {1: [], -1: []}
        for u in np.linspace(0, 2 * math.pi, n):
            h = self.eye[0] * math.cos(u) + self.eye[1] * math.sin(u)
            f = self.d[:, 1] * h - self.d[:, 0] * self.eye[2]
            g = np.roll(f, -1)
            for sg in (1, -1):
                k = int(np.nonzero((sg * f <= 0) & (sg * g > 0))[0][0])
                w = f[k] / (f[k] - g[k])
                two[sg].append(self.at((k + 0.5 + w) / len(f), u))
        for sg in (1, -1):
            for vis, run in self.runs(two[sg]):
                if vis and len(run) >= 4:
                    c.path([self.view(p) for p in run], color=color, width=width)

    def mesh(self, c, nu=24, ns=12, color="light", width=style.CONSTR):
        for k in range(nu):
            u = 2 * math.pi * k / nu
            self.draw(c, [self.at(s, u) for s in np.linspace(0, 1, 121)], color, width, back=None)
        for k in range(ns):
            self.draw(c, [self.at(k / ns, u) for u in np.linspace(0, 2 * math.pi, 241)], color, width, back=None)


def circle_profile(R, r, n=240):
    return [(R + r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def rk4(f, z, h, n):
    out = [np.array(z, dtype=float)]
    for _ in range(n):
        z = out[-1]
        a = f(z)
        b = f(z + h / 2 * a)
        d = f(z + h / 2 * b)
        e = f(z + h * d)
        out.append(z + h / 6 * (a + 2 * b + 2 * d + e))
    return out


def ellip_k(x):
    """The complete elliptic integral K with the modulus x, by the arithmetic-geometric mean."""
    a, b = 1.0, math.sqrt((1 - x) * (1 + x))
    for _ in range(40):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return math.pi / (2 * a)


def pendulum_action(e, n=200):
    """The action of one closed level curve of p^2/2 - cos q = e, by the midpoint rule."""
    if e > 1:
        q = (np.arange(n) + 0.5) * 2 * math.pi / n
        return float(np.sqrt(2 * (e + np.cos(q))).sum() / n)
    a = math.acos(-e)
    s = (np.arange(n) + 0.5) * math.pi / n
    q = -a * np.cos(s)
    return float((np.sqrt(np.maximum(0, 2 * (e + np.cos(q)))) * a * np.sin(s)).sum() / n)
