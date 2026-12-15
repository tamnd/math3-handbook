"""Helpers for the figures of S7, Chapter 6 (the area of a rectangle). It has no @figure, so it draws nothing by
itself, and its name does not start with "_", so only the figures of Chapter 6 that import it depend on it.

rect() gives the corners of a rectangle, squares() draws a rectangle cut into unit squares, dim() writes a length at
the middle of a side, area() is the shoelace area of a polygon and perimeter() the length round it; the figures
assert their numbers with these two.

Look: outlines in ink, fills in tints of the accent, cut lines dashed, so the picture reads in grey. Labels at 10 pt.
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
    """The corners of the rectangle with its lower left corner at (x, y), counterclockwise."""
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def area(ps):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ps, ps[1:] + ps[:1]))) / 2


def perimeter(ps):
    return sum(math.dist(p, q) for p, q in zip(ps, ps[1:] + ps[:1]))


def squares(c, x, y, w, h, step=1.0, fill=None, width=LINE):
    """A w by h rectangle at (x, y) with the lines of its squares of side `step` (thin) and its outline."""
    c.polygon(rect(x, y, w, h), fill=fill, width=width)
    k = 1
    while k * step < w - 1e-9:
        c.segment((x + k * step, y), (x + k * step, y + h), width=THIN)
        k += 1
    k = 1
    while k * step < h - 1e-9:
        c.segment((x, y + k * step), (x + w, y + k * step), width=THIN)
        k += 1


def dim(c, p, q, text, pos, size="normalsize"):
    """Write `text` at the middle of the side pq, on the side `pos`."""
    c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), text, pos=pos, size=size)


def mid(ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))
