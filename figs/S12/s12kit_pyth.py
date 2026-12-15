"""Helpers for the figures of S12, Chapter 9 (the Pythagorean theorem). It has no @figure, so it draws nothing by
itself, and its name does not start with _, so a change here draws again only the figures that import it.

    LINE, LIGHT, MID, DARK  the outline width and three tints of the accent: a triangle, a square, a result
    poly_area               the area of a polygon from its corners (the shoelace sum)
    dist2                   the square of the distance between two points
    square_on               the four corners of the square on the segment pq, on the left of the direction p to q
    centre                  the mean of a list of points
    tri                     a triangle with a light fill and an outline

Look: triangles in a light tint with a thin outline, the squares on the sides in a middle tint, the part that the
text names in the darkest tint, helpers muted.
"""

from __future__ import annotations

import numpy as np

from mhb.figlib import tint

LINE = 0.8
LIGHT = tint("accent", 0.85)
MID = tint("accent", 0.6)
DARK = tint("accent", 0.4)


def poly_area(pts) -> float:
    pts = [tuple(map(float, p)) for p in pts]
    s = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


def dist2(p, q) -> float:
    d = np.asarray(q, float) - np.asarray(p, float)
    return float(d @ d)


def square_on(p, q) -> list:
    """The corners p, q, q + n, p + n of the square on pq, where n is pq turned a quarter turn counterclockwise."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    n = np.array([-d[1], d[0]])
    return [p, q, q + n, p + n]


def centre(pts):
    return np.mean(np.asarray(pts, float), axis=0)


def tri(c, pts, fill=LIGHT, color="ink", width=LINE):
    c.polygon([tuple(map(float, p)) for p in pts], fill=fill, color=color, width=width)
