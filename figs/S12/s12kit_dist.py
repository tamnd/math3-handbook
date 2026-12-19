"""Helpers for the figures of S12 Chapter 10, distance in the coordinate plane. It has no @figure, so it draws nothing
by itself, and its name does not start with _, so a change here draws again only the figures that import it.

    plane       the coordinate plane with a light grid, two axes with arrows and numbers; gives back the map P
    dist2       the square of the distance between two points (in the plane or in space)
    mid         the midpoint of two points
    proj        the page point of a point of space, for a box seen from the front, the right and above
    box         a box with one corner at the origin of space, with its hidden edges dashed

Look: the grid light, the axes in ink, the points and the segment that the text asks about in the accent, the legs
of a right triangle dashed and muted, fills in light tints of the accent.
"""

from __future__ import annotations

import math

import numpy as np

from mhb.figlib import tint

LIGHT = tint("accent", 0.85)
MID = tint("accent", 0.65)
LINE = 0.8


def nf(k: float) -> str:
    """A number as a math label writes it: 3, -2, 2.5."""
    return f"{k:g}"


def plane(c, x0: int, x1: int, y0: int, y1: int, unit: float = 0.5, every: int = 1, names=("x", "y"),
          grid: bool = True, size: str = "scriptsize", numbers: bool = True, halo=(), skip=()):
    """The coordinate plane from x0 to x1 and y0 to y1 (whole numbers, x0 <= 0 <= x1 and y0 <= 0 <= y1), with a
    light grid, the axes with arrows, and numbers at every `every`-th line. Gives back the map from a point (x, y)
    to its place on the canvas. halo names the numbers that a line crosses, as "x4" or "y-1": they get a white halo.
    skip names the numbers that a curve runs through, or that a labelled point already gives: they are left out."""
    def P(p):
        return np.array([float(p[0]) * unit, float(p[1]) * unit])

    if grid:
        for k in range(x0, x1 + 1):
            c.path([P((k, y0)), P((k, y1))], color="light", width=0.4)
        for k in range(y0, y1 + 1):
            c.path([P((x0, k)), P((x1, k))], color="light", width=0.4)
    c.path([P((x0 - 0.5, 0)), P((x1 + 0.6, 0))], color="ink", width=0.7, arrow="->")
    c.path([P((0, y0 - 0.5)), P((0, y1 + 0.6))], color="ink", width=0.7, arrow="->")
    c.label(P((x1 + 0.6, 0)), names[0], pos="below", size="small", gap=2)
    c.label(P((0, y1 + 0.6)), names[1], pos="left", size="small", gap=2)
    if numbers:
        for k in range(x0, x1 + 1):
            if k != 0 and k % every == 0 and f"x{k}" not in skip:
                c.label(P((k, 0)), nf(k), pos="below", size=size, gap=2, halo=f"x{k}" in halo)
        for k in range(y0, y1 + 1):
            if k != 0 and k % every == 0 and f"y{k}" not in skip:
                c.label(P((0, k)), nf(k), pos="left", size=size, gap=2, halo=f"y{k}" in halo)
        c.label(P((0, 0)), "0", pos="below left", size=size, gap=1.5)
    return P


def dist2(p, q) -> float:
    d = np.asarray(q, float) - np.asarray(p, float)
    return float(d @ d)


def mid(p, q):
    return (np.asarray(p, float) + np.asarray(q, float)) / 2


AZ, EL = -58.0, 24.0


def proj(p, o=(0.0, 0.0), az: float = AZ, el: float = EL):
    """The page point of the point p = (x, y, z) of space, with z up, in a parallel view from the azimuth az and the
    elevation el (degrees). The origin of space goes to the page point o."""
    a, e = math.radians(az), math.radians(el)
    e1 = np.array([-math.sin(a), math.cos(a), 0.0])
    e2 = np.array([-math.sin(e) * math.cos(a), -math.sin(e) * math.sin(a), math.cos(e)])
    p = np.asarray(p, dtype=float)
    return np.array([o[0] + p @ e1, o[1] + p @ e2])


def box(c, a: float, b: float, h: float, o=(0.0, 0.0), fill=LIGHT, top=MID, width: float = LINE):
    """Draw the box [0, a] x [0, b] x [0, h] in the view of proj. The faces x = a, y = 0 and z = h are seen; the three
    edges at the hidden corner (0, b, 0) are dashed. Returns the map of space to the page."""
    def Q(p):
        return proj(p, o)

    front = [(a, 0, 0), (a, b, 0), (a, b, h), (a, 0, h)]
    side = [(0, 0, 0), (a, 0, 0), (a, 0, h), (0, 0, h)]
    lid = [(0, 0, h), (a, 0, h), (a, b, h), (0, b, h)]
    for face, col in ((front, fill), (side, fill), (lid, top)):
        c.polygon([Q(p) for p in face], fill=col, color="ink", width=width)
    for q in ((a, b, 0), (0, 0, 0), (0, b, h)):
        c.segment(Q((0, b, 0)), Q(q), color="muted", width=0.5, dash="dashed")
    return Q
