"""Helpers for the figures of S7, Chapter 7 (cut and move: parallelograms, triangles and trapezoids). It has no
@figure, so it draws nothing by itself, and its name does not start with "_", so only the figures of Chapter 7 that
import it depend on it.

area() is the shoelace area of a polygon; half_turn() turns a polygon a half turn about a point; foot() is the foot
of the perpendicular from a point to a line; height() draws a dashed height with its right angle mark; dim() writes a
length at the middle of a side; moved() draws a piece in its old place (dashed) and in its new place, with an arrow.

Look: outlines in ink, fills in tints of the accent, cut lines and heights dashed, so the picture reads in grey.
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.9
THIN = 0.35
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
PALE = tint("muted", 0.88)


def kid(c, size: str = "normalsize"):
    return sk.kid(c, size)


def rect(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def area(ps):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ps, ps[1:] + ps[:1]))) / 2


def close(a, b, eps=1e-9):
    return abs(a - b) < eps


def half_turn(ps, m):
    """The polygon ps turned a half turn about the point m."""
    return [(2 * m[0] - x, 2 * m[1] - y) for x, y in ps]


def midpoint(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def mid(ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))


def foot(p, a, b):
    """The foot of the perpendicular from p to the line ab."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def dist(p, q):
    return math.dist(p, q)


def height(c, top, f, toward, text=None, pos="right", s=5.0):
    """A dashed height from top down to its foot f, with the right angle mark at f toward the point `toward` on the
    base line, and the length `text` beside its middle."""
    c.segment(top, f, width=0.7, dash="dashed")
    c.right_angle(f, top, toward, s=s)
    if text:
        c.text(midpoint(top, f), text, pos=pos)


def dim(c, p, q, text, pos, size="normalsize"):
    c.text(midpoint(p, q), text, pos=pos, size=size)


def moved(c, old, new, fill=SHADE, via=None):
    """A piece in its old place (dashed outline, no fill) and in its new place (filled), with an arrow from the old
    place to the new one: straight between the middles, or a smooth curve through the points `via`."""
    c.polygon(old, fill=None, width=0.6, dash="dashed")
    c.polygon(new, fill=fill, width=0.6)
    if via is None:
        c.arrow(mid(old), mid(new), width=0.6)
    else:
        c.path(via, width=0.6, arrow="->", smooth=True)
