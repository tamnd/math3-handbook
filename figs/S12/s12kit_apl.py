"""Helpers for the figures of S12, Chapter 1 (Angles at a crossing and on parallel lines). It has no @figure, so it
draws nothing by itself, and its name does not start with _, so a change here draws again only the figures of
Chapter 1 that import it.

    polar          the point at a distance and a direction from a centre
    direction      the direction of the ray from p to q, in degrees from 0 to 360
    between        the size of the angle from the direction a counterclockwise to the direction b
    meet           the crossing point of two lines, each given by a point and a direction
    full_line      a long segment through a point in a direction: a line of the figure, with an optional name
    par_marks      n small arrowheads on a line: the mark of parallel lines
    mark           the mark of an angle at a vertex between two directions, with a label

Look: lines in ink at 1 pt, the marks of the angles in the accent, the parallel lines with arrowheads, construction
lines muted and dashed. Labels at 12 pt (kid size).
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

ARM = 1.0
THICK = 2.2
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)


def kid(c, size: str = "large"):
    return sk.kid(c, size)


def polar(centre, r, deg):
    a = math.radians(deg)
    return (centre[0] + r * math.cos(a), centre[1] + r * math.sin(a))


def direction(p, q) -> float:
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) % 360


def between(a: float, b: float) -> float:
    """The angle from the direction a counterclockwise to the direction b, from 0 to 360."""
    return (b - a) % 360


def meet(p, a: float, q, b: float):
    """The crossing point of the line through p in the direction a and the line through q in the direction b."""
    u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    v = (math.cos(math.radians(b)), math.sin(math.radians(b)))
    det = u[0] * (-v[1]) - u[1] * (-v[0])
    assert abs(det) > 1e-9, "the two lines are parallel"
    rx, ry = q[0] - p[0], q[1] - p[1]
    s = (rx * (-v[1]) - ry * (-v[0])) / det
    return (p[0] + s * u[0], p[1] + s * u[1])


def full_line(c, p, deg, back, ahead, name=None, color="ink", width=ARM, dash="solid", pos="auto"):
    """The segment from `back` units behind p to `ahead` units ahead of p, in the direction deg. The name goes at the
    far end. Gives back the two ends."""
    a, b = polar(p, -back, deg), polar(p, ahead, deg)
    c.segment(a, b, color=color, width=width, dash=dash)
    if name:
        c.label(b, name, pos=pos, color=color)
    return a, b


def par_marks(c, p, deg, n: int = 1, s: float = 0.13, color="ink"):
    """n small arrowheads at the point p of a line in the direction deg, pointing along the line."""
    for k in range(n):
        tip = polar(p, (k - (n - 1) / 2) * 0.16, deg)
        c.path([polar(tip, s, deg + 150), tip, polar(tip, s, deg - 150)], color=color, width=0.9)


def mark(c, v, a: float, b: float, label=None, r: float = 13.0, color="accent", fill=False):
    """The mark of the angle at v from the direction a counterclockwise to the direction b."""
    c.angle(v, polar(v, 1, a), polar(v, 1, b), label=label, r=r, color=color, fill=fill)
