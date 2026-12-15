"""Helpers for the figures of S7, Chapter 9 (how much paint for a circle? the area of a circle). It has no @figure,
so it draws nothing by itself, and its name does not start with "_", so only the figures of Chapter 9 that import it
depend on it.

PI is 3.14, the value that the chapter uses in its sums. circ() is the area 3.14 x r x r. polar() gives a point at a
distance and an angle from another point. sector() gives the outline of a sector as a list of points. shoelace() is
the area of a polygon. strip() lays n sectors of a circle top to bottom, as in the cut-and-move proof.

Look: outlines in ink, fills in tints of the accent, cut lines and heights dashed, so the picture reads in grey.
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.9
THIN = 0.5
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
PALE = tint("muted", 0.88)
PI = 3.14


def kid(c, size: str = "normalsize"):
    return sk.kid(c, size)


def close(a, b, eps=1e-9):
    return abs(a - b) < eps


def circ(r):
    """The area of a circle of radius r, with 3.14 for pi."""
    return PI * r * r


def polar(v, r, deg):
    a = math.radians(deg)
    return (v[0] + r * math.cos(a), v[1] + r * math.sin(a))


def sector(o, r, a0, a1, n=40):
    """The outline of the sector of the circle (o, r) from a0 to a1 degrees, counterclockwise: the centre, then the
    arc."""
    if a1 < a0:
        a1 += 360
    return [o] + [polar(o, r, a0 + (a1 - a0) * k / n) for k in range(n + 1)]


def shoelace(ps):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ps, ps[1:] + ps[:1]))) / 2


def dim(c, p, q, text, pos, size="normalsize"):
    """Write `text` at the middle of the segment pq, on the side `pos`."""
    c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), text, pos=pos, size=size)


def strip(n, r, x0=0.0, y0=0.0, m=16):
    """Lay the n sectors of a circle of radius r top to bottom, as in the cut-and-move proof. The sectors with the
    arc at the bottom have their tip at the top, and the others the other way. Returns (down, up, base, h): the two
    lists of sector outlines, the length of the base of the shape, and its height. Neighbours share a straight side."""
    assert n % 2 == 0
    al = math.pi / n                       # half the angle of one sector
    w = 2 * r * math.sin(al)               # the chord of one sector
    h = r * math.cos(al)                   # the distance from the tip to the chord
    down, up = [], []
    for k in range(n // 2):
        tip = (x0 + k * w + w / 2, y0 + h)
        arc = [(tip[0] + r * math.sin(t), tip[1] - r * math.cos(t)) for t in (-al + 2 * al * j / m for j in range(m + 1))]
        down.append([tip] + arc)
        tip2 = (x0 + (k + 1) * w, y0)
        arc2 = [(tip2[0] + r * math.sin(t), tip2[1] + r * math.cos(t)) for t in (-al + 2 * al * j / m for j in range(m + 1))]
        up.append([tip2] + arc2)
    # neighbours fit: the right side of down[k] is the left side of up[k]
    for k in range(n // 2):
        a, b = down[k], up[k]
        assert math.dist(a[-1], b[0]) < 1e-9 and math.dist(a[0], b[1]) < 1e-9
    return down, up, (n // 2) * w, h
