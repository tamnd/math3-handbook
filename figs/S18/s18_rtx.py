"""Helpers for the figures of S18, Chapter 2 (roots and fractional exponents). It has no @figure, so it draws nothing
by itself. cube() draws a cube in oblique view: the front face as a square, the top and the right face as
parallelograms that go back at 45 degrees with half depth.
"""

from __future__ import annotations

import math

from mhb.figlib import tint

DEPTH = 0.5          # the receding edges are drawn at half length
ANG = math.radians(40)
FRONT = tint("accent", 0.85)
TOP = tint("accent", 0.7)
SIDE = tint("accent", 0.55)


def back(s):
    """The offset of a receding edge of length s."""
    return (DEPTH * s * math.cos(ANG), DEPTH * s * math.sin(ANG))


def cube(c, x, y, s, grid: int = 0, fills=(FRONT, TOP, SIDE), dash: str = "solid", width: float = 0.8):
    """A cube with the edge s, the front lower left corner at (x, y). grid > 0 draws grid lines of unit cubes."""
    dx, dy = back(s)
    f = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
    t = [(x, y + s), (x + s, y + s), (x + s + dx, y + s + dy), (x + dx, y + s + dy)]
    r = [(x + s, y), (x + s + dx, y + dy), (x + s + dx, y + s + dy), (x + s, y + s)]
    for pts, col in ((f, fills[0]), (t, fills[1]), (r, fills[2])):
        c.polygon(pts, fill=col, color="ink", width=width, dash=dash)
    if grid > 1:
        k = s / grid
        for i in range(1, grid):
            c.segment((x + i * k, y), (x + i * k, y + s), color="ink", width=0.4)
            c.segment((x, y + i * k), (x + s, y + i * k), color="ink", width=0.4)
            bx, by = back(i * k)
            c.segment((x + bx, y + s + by), (x + s + bx, y + s + by), color="ink", width=0.4)
            c.segment((x + i * k, y + s), (x + i * k + dx, y + s + dy), color="ink", width=0.4)
            c.segment((x + s + bx, y + by), (x + s + bx, y + s + by), color="ink", width=0.4)
            c.segment((x + s, y + i * k), (x + s + dx, y + i * k + dy), color="ink", width=0.4)
    return (x, y, s)
