"""Helpers for the figures of the front matter of S7 Shapes, Area and Volume. It has no @figure, so it draws nothing
by itself, and its name does not start with "_", so only the figures that import it depend on it.

rect() and grid() draw on square paper; cubes() draws a set of unit cubes in an oblique view, back to front, so that
the faces in front cover the faces behind; ellipse() gives the points of an ellipse for the solids; ruler() draws a
ruler in centimetres with a tick at each millimetre.

Look: outlines in ink, fills in tints of the accent (front faces darker than top faces, right faces darkest), so
the picture reads in grey. Labels at 12 pt (kid size).
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.8
THIN = 0.5
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
FRONT = tint("accent", 0.6)
TOP = tint("accent", 0.85)
SIDE = tint("accent", 0.4)
DX, DY = 0.45, 0.32          # the oblique view: one unit of depth goes this far right and up


def kid(c, size: str = "large"):
    return sk.kid(c, size)


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=LINE, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, dash=dash)


def grid(c, x0, y0, nx, ny, cell=1.0, color="muted", width=0.4):
    """The lines of square paper: nx by ny cells of side `cell` from (x0, y0)."""
    for i in range(nx + 1):
        c.segment((x0 + i * cell, y0), (x0 + i * cell, y0 + ny * cell), color=color, width=width)
    for j in range(ny + 1):
        c.segment((x0, y0 + j * cell), (x0 + nx * cell, y0 + j * cell), color=color, width=width)


def oblique(x, y, z, at=(0.0, 0.0), u=1.0):
    """The page point of the space point (x, y, z): x to the right, y into the page, z up."""
    return (at[0] + u * (x + DX * y), at[1] + u * (z + DY * y))


def cubes(c, cells, at=(0.0, 0.0), u=1.0, width=THIN):
    """Unit cubes at the integer cells (i, j, k), drawn back to front: larger depth j first, then from the bottom up,
    then from left to right. Each cube draws its front, top and right faces; the cubes in front cover the rest."""
    cells = sorted(set(cells), key=lambda t: (-t[1], t[2], t[0]))
    for i, j, k in cells:
        P = lambda x, y, z: oblique(x, y, z, at, u)  # noqa: E731
        c.polygon([P(i, j, k), P(i + 1, j, k), P(i + 1, j, k + 1), P(i, j, k + 1)], fill=FRONT, width=width)
        c.polygon([P(i, j, k + 1), P(i + 1, j, k + 1), P(i + 1, j + 1, k + 1), P(i, j + 1, k + 1)], fill=TOP,
                  width=width)
        c.polygon([P(i + 1, j, k), P(i + 1, j + 1, k), P(i + 1, j + 1, k + 1), P(i + 1, j, k + 1)], fill=SIDE,
                  width=width)
    return len(cells)


def box_cells(a, b, h):
    """The cells of a box a cubes long, b cubes deep and h cubes high."""
    return [(i, j, k) for i in range(a) for j in range(b) for k in range(h)]


def ellipse(cx, cy, rx, ry, a0=0.0, a1=360.0, n=72):
    """The points of an ellipse (or of an arc of it, from a0 to a1 degrees)."""
    out = []
    for t in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * t / n)
        out.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    return out


def ruler(c, lo_mm=0, hi_mm=100, u=0.6, at=(0.0, 0.0), h=0.8, unit="cm", size="normalsize", every=1):
    """A ruler from lo_mm to hi_mm millimetres; u is the drawing length of 1 cm; the top edge is at y = at[1] and
    the ticks hang down from it. A number at every `every` centimetres. Gives back the map from mm to x."""
    assert lo_mm % 10 == 0 and hi_mm % 10 == 0 and lo_mm < hi_mm
    x0, y0 = at

    def X(mm):
        return x0 + (mm - lo_mm) * u / 10

    rect(c, X(lo_mm) - 0.25, y0 - h, X(hi_mm) + 0.25, y0, fill=LIGHT)
    for mm in range(lo_mm, hi_mm + 1):
        # short ticks, so that the numbers under the long ones stay inside the ruler
        t = 0.3 if mm % 10 == 0 else (0.2 if mm % 5 == 0 else 0.12)
        c.segment((X(mm), y0), (X(mm), y0 - t), color="ink", width=0.7 if mm % 10 == 0 else 0.35)
        if mm % (10 * every) == 0:
            c.label((X(mm), y0 - 0.3), str(mm // 10), pos="below", size=size, gap=0.3)
    if unit:
        c.text((X(hi_mm) + 0.3, y0 - 0.5), unit, pos="right", size=size)
    return X
