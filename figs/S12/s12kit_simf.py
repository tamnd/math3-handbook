"""Helpers for the figures of S12 Chapter 6, Same shape, different size. It has no @figure, so it draws nothing by
itself, and its name does not start with _, so a change here draws again only the figures that import it.

    enlarge                    the enlargement with a centre and a scale factor, as a function of a point
    dist, area                 the distance of two points, the signed area of a polygon
    meet, foot                 the point where two lines meet, the foot of the perpendicular from a point
    parallel                   True when two segments are parallel
    START, IMAGE, MIDDLE       light tint for a start shape, the accent tint for an image, a tint between

Look: the start in a light tint with a thin outline, the image in the accent, construction lines muted and dashed.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

LINE = 0.8
START = tint("accent", 0.85)
IMAGE = tint("accent", 0.55)
MIDDLE = tint("accent", 0.7)


def P(x, y):
    return np.array([x, y], dtype=float)


def enlarge(p, c, k):
    """The enlargement with the centre c and the scale factor k: p goes to c + k (p - c)."""
    p, c = np.asarray(p, float), np.asarray(c, float)
    return c + k * (p - c)


def dist(p, q) -> float:
    return float(math.hypot(q[0] - p[0], q[1] - p[1]))


def area(pts) -> float:
    """The signed area of a polygon: positive when the corners go counterclockwise."""
    s = 0.0
    pts = [tuple(p) for p in pts]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        s += x0 * y1 - x1 * y0
    return s / 2


def meet(a, b, c, d):
    """The point where the line through a and b meets the line through c and d."""
    a, b, c, d = (np.asarray(t, float) for t in (a, b, c, d))
    r, s = b - a, d - c
    den = r[0] * s[1] - r[1] * s[0]
    t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / den
    return a + t * r


def foot(p, a, b):
    """The foot of the perpendicular from p to the line through a and b."""
    p, a, b = (np.asarray(t, float) for t in (p, a, b))
    d = b - a
    return a + (np.dot(p - a, d) / np.dot(d, d)) * d


def parallel(a, b, c, d) -> bool:
    r, s = np.asarray(b, float) - np.asarray(a, float), np.asarray(d, float) - np.asarray(c, float)
    return abs(r[0] * s[1] - r[1] * s[0]) < 1e-9
