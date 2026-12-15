"""Helpers for the figures of the S7 milestone check (back matter). It has no @figure, so it draws nothing by itself,
and its name does not start with "_", so only the milestone figures that import it depend on it.

dim() writes a length beside a side, and polar() gives a point at a distance and an angle from another point.
Look: outlines in ink, fills in tints of the accent, heights dashed. Labels at kid size.
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.9
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)


def kid(c, size: str = "normalsize"):
    return sk.kid(c, size)


def polar(v, r, deg):
    a = math.radians(deg)
    return (v[0] + r * math.cos(a), v[1] + r * math.sin(a))


def dim(c, p, q, text, pos):
    """Write `text` at the middle of the side pq, on the side `pos`."""
    c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), text, pos=pos, size="normalsize")


def shoelace(ps):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ps, ps[1:] + ps[:1]))) / 2
