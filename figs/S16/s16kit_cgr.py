"""Helpers for the figures of S16, Chapter 2 (congruent triangles): triangles with names at the corners, tick marks
of equal sides and arcs of equal angles.

Method: the corners are numbers; a name goes on the side of the corner away from the centre of the shape, so that
it never sits on a side. An angle mark always runs from one arm to the other the short way round.
"""
import math

import numpy as np

from mhb.figlib import tint

FILL = tint("series1", 0.85)
FILL2 = tint("series2", 0.85)


def away(p, centre) -> float:
    """The direction in degrees from the centre to p: the place of the name of the corner p."""
    return math.degrees(math.atan2(p[1] - centre[1], p[0] - centre[0]))


def names(c, pts: dict, centre=None, color="ink"):
    """The names of the points, each away from the centre of the points (or of a given centre)."""
    if centre is None:
        centre = np.mean(np.array(list(pts.values()), float), axis=0)
    for k, p in pts.items():
        c.label(p, k, pos=away(p, centre), color=color, gap=2.4)


def tri(c, p, q, r, fill=None, color="ink"):
    c.polygon([p, q, r], fill=fill, color=color)


def ang(c, v, a, b, n: int = 1, color="ink", r: float = 10.0):
    """n arcs at the corner v between the rays toward a and b, the short way round."""
    v, a, b = (np.asarray(x, float) for x in (v, a, b))
    cr = (a - v)[0] * (b - v)[1] - (a - v)[1] * (b - v)[0]
    if cr < 0:
        a, b = b, a
    for i in range(n):
        c.angle(v, a, b, r=r + 3.0 * i, color=color)


def dist(p, q) -> float:
    return float(np.hypot(p[0] - q[0], p[1] - q[1]))


def check(name: str, got: float, want: float):
    assert abs(got - want) < 1e-6, (name, got, want)
