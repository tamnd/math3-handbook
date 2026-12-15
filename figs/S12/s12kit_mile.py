"""Helpers for the figures of the S12 milestone check. It has no @figure, so it draws nothing by itself, and its
name does not start with _, so a change here draws again only the figures that import it.

    meet          the point where two lines meet, each given by a point and a direction
    tri_area      the area of a triangle from its corners
    poly_area     the area of a polygon from its corners (the shoelace sum)

Look: the triangles in a light tint of the accent, the squares that matter in a darker tint, outlines in ink.
"""

from __future__ import annotations

import numpy as np

from mhb.figlib import tint

LINE = 0.8
TRI = tint("accent", 0.8)
SQ = tint("accent", 0.5)


def meet(p, u, q, v):
    """The point p + s u that is also q + t v."""
    p, u, q, v = (np.asarray(x, float) for x in (p, u, q, v))
    s, _ = np.linalg.solve(np.column_stack([u, -v]), q - p)
    return p + s * u


def poly_area(pts) -> float:
    s = 0.0
    for (x0, y0), (x1, y1) in zip(pts, list(pts[1:]) + [pts[0]]):
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


def tri_area(a, b, c) -> float:
    return poly_area([a, b, c])
