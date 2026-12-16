"""Shared drawing for the figures of G2, Chapter 7 (no figure here): the unit sphere seen from far away in a given
direction (an orthographic view), with the hidden half of each curve drawn dashed and muted.

Each point is computed in R^3 and then projected, so a drawing cannot disagree with the numbers of its caption.
"""

import math

import numpy as np

from mhb.figlib import FILL, tint


def sph(lat, lon):
    """The point of the unit sphere with latitude lat and longitude lon, in degrees, with the z axis up."""
    f, l = math.radians(lat), math.radians(lon)
    return np.array([math.cos(f) * math.cos(l), math.cos(f) * math.sin(l), math.sin(f)])


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def slerp(p, q, n=60):
    """n points on the shorter arc of the great circle from p to q."""
    p, q = unit(p), unit(q)
    w = math.acos(np.clip(p @ q, -1, 1))
    return [(math.sin((1 - t) * w) * p + math.sin(t * w) * q) / math.sin(w) for t in np.linspace(0, 1, n)]


def circle(n, h=0.0, k=240):
    """The circle of the points x of the sphere with <x, n> = h, for a unit vector n: a great circle when h = 0."""
    n = unit(n)
    a = unit(np.cross(n, [0.0, 0.0, 1.0]) if abs(n[2]) < 0.9 else np.cross(n, [1.0, 0.0, 0.0]))
    b = np.cross(n, a)
    r = math.sqrt(1 - h * h)
    return [h * n + r * (math.cos(t) * a + math.sin(t) * b) for t in np.linspace(0, 2 * math.pi, k)]


def tangent(p, q):
    """The unit tangent vector at p of the great circle arc from p toward q."""
    t = q - (q @ p) * p
    return t / np.linalg.norm(t)


class View:
    """An orthographic view of the sphere from the direction of the point sph(lat, lon), turned by roll degrees."""

    def __init__(self, lat, lon, roll=0.0):
        self.eye = sph(lat, lon)
        up = np.array([0.0, 0.0, 1.0]) if abs(lat) < 89 else np.array([-math.cos(math.radians(lon)),
                                                                        -math.sin(math.radians(lon)), 0.0])
        right = unit(np.cross(up, self.eye))
        up = np.cross(self.eye, right)
        r = math.radians(roll)
        self.right = math.cos(r) * right + math.sin(r) * up
        self.up = -math.sin(r) * right + math.cos(r) * up

    def P(self, p):
        return np.array([p @ self.right, p @ self.up])

    def front(self, p):
        return p @ self.eye >= -1e-9

    def outline(self, c, color="ink", width=0.8):
        c.circle((0, 0), 1, color=color, width=width)

    def curve(self, c, pts, color="ink", width=1.0, back=True, dash="solid"):
        """Draw a curve of points of the sphere: the visible part solid, the hidden part dashed and muted."""
        runs, cur, side = [], [], None
        for p in pts:
            s = bool(self.front(p))
            if side is None or s == side:
                cur.append(p)
            else:
                cur.append(p)
                runs.append((side, cur))
                cur = [p]
            side = s
        runs.append((side, cur))
        for s, run in runs:
            if len(run) < 2:
                continue
            q = [self.P(p) for p in run]
            if s:
                c.path(q, color=color, width=width, dash=dash)
            elif back:
                c.path(q, color="muted", width=0.5, dash="dashed")

    def region(self, c, pts, color="accent", k=0.75):
        """Fill a region of the front half, given by its boundary points."""
        c.path([self.P(p) for p in pts], color=None, fill=tint(color, k), closed=True, layer=FILL)

    def point(self, c, p, label=None, pos="auto", **kw):
        c.point(self.P(p), label, pos=pos, hollow=not self.front(p), **kw)

    def angle(self, c, v, a, b, r=0.16, color="ink", n=30, label=None, pos="auto"):
        """A small arc at the vertex v between the great circle arcs toward a and toward b."""
        ta, tb = tangent(v, a), tangent(v, b)
        th = math.acos(np.clip(ta @ tb, -1, 1))
        w = unit(tb - (tb @ ta) * ta)
        pts = [math.cos(r) * v + math.sin(r) * (math.cos(t) * ta + math.sin(t) * w) for t in np.linspace(0, th, n)]
        c.path([self.P(p) for p in pts], color=color, width=0.6)
        if label:
            m = pts[n // 2]
            c.label(self.P(m), label, pos=pos)
        return th

