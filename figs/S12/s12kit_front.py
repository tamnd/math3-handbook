"""Helpers for the figures of the S12 front matter. It has no @figure, so it draws nothing by itself, and its name
does not start with _, so a change here draws again only the figures that import it.

    FLAG                    the corners of a small flag: a pole with a triangle at its top, with no symmetry
    slide, flip, turn, stretch   the four moves of the book, as functions of a point
    draw_flag               the flag as a filled outline, light for the start and in the accent for the image

Look: the start in a light tint with a thin outline, the image in the accent, construction lines muted.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

LINE = 0.8
START = tint("accent", 0.85)
IMAGE = tint("accent", 0.45)

# a pole from (0, 0) to (0, 2), and a flag from (0, 2) to (1.2, 1.6) to (0, 1.2); no line or turn maps it to itself
FLAG = [(0.0, 0.0), (0.15, 0.0), (0.15, 1.2), (1.2, 1.6), (0.15, 2.0), (0.0, 2.0)]


def slide(p, v):
    return (p[0] + v[0], p[1] + v[1])


def flip_x(p, a):
    """The flip in the vertical line x = a."""
    return (2 * a - p[0], p[1])


def turn(p, c, deg):
    """The turn about c through deg degrees, counterclockwise."""
    t = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(t) - y * math.sin(t), c[1] + x * math.sin(t) + y * math.cos(t))


def stretch(p, c, k):
    return (c[0] + k * (p[0] - c[0]), c[1] + k * (p[1] - c[1]))


def area(pts) -> float:
    """The signed area of a polygon: positive when the corners go counterclockwise."""
    s = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        s += x0 * y1 - x1 * y0
    return s / 2


def sides(pts) -> list[float]:
    return [float(np.hypot(x1 - x0, y1 - y0)) for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])]


def draw_flag(c, pts, image: bool = False):
    c.polygon(pts, fill=IMAGE if image else START, color="ink", width=LINE)
