"""Helpers for the figures of S7, Chapter 10 (cubes and boxes: volume). It has no @figure, so it draws nothing by
itself, and its name does not start with "_", so only the figures of Chapter 10 that import it depend on it.

The view is slanted (an oblique view): a point (x, y, z) of space, with x to the right, y away from the reader and
z up, goes to (x + y * DX, z + y * DY) on the page, so the depth is drawn at 35 degrees and half size. In this view
the reader sees the front face, the top face and the right face of each cube.

cubes() draws unit cubes from the back to the front (the largest y first, then the lowest z, then the smallest x),
so that a cube in front paints over the parts of the cubes behind it that it hides. hidden() lists the cubes that
show no face in this view. box() draws a box with its three faces in view and, if asked, the unit squares on them.
glass() draws the twelve edges of a glass box, with the three edges at the back corner dashed. dim() writes a length
at the middle of an edge.

Look: outlines in ink, fronts in a light tint of the accent, tops darker, right faces in between, so that the
picture reads in grey.
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.8
THIN = 0.35
ANG = math.radians(35)
DX, DY = 0.5 * math.cos(ANG), 0.5 * math.sin(ANG)

FRONT = tint("accent", 0.85)
TOP = tint("accent", 0.55)
SIDE = tint("accent", 0.7)
PALE = tint("muted", 0.9)
PALE_TOP = tint("muted", 0.75)
PALE_SIDE = tint("muted", 0.83)
WATER = tint("accent", 0.8)

ACCENT = (FRONT, TOP, SIDE)
GREY = (PALE, PALE_TOP, PALE_SIDE)


def kid(c, size: str = "normalsize"):
    return sk.kid(c, size)


def P(x, y, z, o=(0.0, 0.0)):
    """The point of the page for the point (x, y, z) of space, with the origin of space at the page point o."""
    return (o[0] + x + y * DX, o[1] + z + y * DY)


def faces(x, y, z, a, b, h, o=(0.0, 0.0)):
    """The front, top and right faces of the box from (x, y, z) to (x + a, y + b, z + h), as page polygons."""
    front = [P(x, y, z, o), P(x + a, y, z, o), P(x + a, y, z + h, o), P(x, y, z + h, o)]
    top = [P(x, y, z + h, o), P(x + a, y, z + h, o), P(x + a, y + b, z + h, o), P(x, y + b, z + h, o)]
    side = [P(x + a, y, z, o), P(x + a, y + b, z, o), P(x + a, y + b, z + h, o), P(x + a, y, z + h, o)]
    return front, top, side


def order(cells):
    """The cubes in the order to draw them: back to front, bottom to top, left to right."""
    return sorted(cells, key=lambda q: (-q[1], q[2], q[0]))


def hidden(cells):
    """The cubes whose front, top and right faces are all covered by other cubes of the solid."""
    s = set(cells)
    return [(x, y, z) for x, y, z in cells if (x, y - 1, z) in s and (x, y, z + 1) in s and (x + 1, y, z) in s]


def block(l, w, h, x0=0, y0=0, z0=0):
    """The unit cubes of a box l long, w deep and h high, with its corner at (x0, y0, z0)."""
    return [(x0 + i, y0 + j, z0 + k) for i in range(l) for j in range(w) for k in range(h)]


def cubes(c, cells, o=(0.0, 0.0), colors=ACCENT, width=0.55, paint=None):
    """Draw unit cubes. paint, if given, maps a cube to its three colours (front, top, right)."""
    for q in order(cells):
        fr, tp, sd = faces(*q, 1, 1, 1, o)
        cf, ct, cs = paint(q) if paint else colors
        c.polygon(fr, fill=cf, width=width)
        c.polygon(tp, fill=ct, width=width)
        c.polygon(sd, fill=cs, width=width)


def box(c, l, w, h, o=(0.0, 0.0), colors=ACCENT, width=LINE, grid=False, at=(0, 0, 0)):
    """A box l by w by h with its three faces in view. grid=True draws the unit squares on the three faces."""
    x, y, z = at
    fr, tp, sd = faces(x, y, z, l, w, h, o)
    c.polygon(fr, fill=colors[0], width=width)
    c.polygon(tp, fill=colors[1], width=width)
    c.polygon(sd, fill=colors[2], width=width)
    if grid:
        for i in range(1, l):
            c.segment(P(x + i, y, z, o), P(x + i, y, z + h, o), width=THIN)
            c.segment(P(x + i, y, z + h, o), P(x + i, y + w, z + h, o), width=THIN)
        for k in range(1, h):
            c.segment(P(x, y, z + k, o), P(x + l, y, z + k, o), width=THIN)
            c.segment(P(x + l, y, z + k, o), P(x + l, y + w, z + k, o), width=THIN)
        for j in range(1, w):
            c.segment(P(x, y + j, z + h, o), P(x + l, y + j, z + h, o), width=THIN)
            c.segment(P(x + l, y + j, z, o), P(x + l, y + j, z + h, o), width=THIN)


def glass(c, l, w, h, o=(0.0, 0.0), width=LINE):
    """The twelve edges of a glass box. The three edges that meet at the back bottom left corner are dashed."""
    v = {(i, j, k): P(i * l, j * w, k * h, o) for i in (0, 1) for j in (0, 1) for k in (0, 1)}
    back = (0, 1, 0)
    for p in v:
        for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            q = tuple(a + b for a, b in zip(p, d))
            if q in v:
                dash = "dashed" if back in (p, q) else "solid"
                c.segment(v[p], v[q], width=width if dash == "solid" else 0.5, dash=dash)


def dim(c, p, q, text, pos, size="normalsize"):
    c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), text, pos=pos, size=size)


def dims(c, l, w, h, tl, tw, th, o=(0.0, 0.0), at=(0, 0, 0)):
    """Write the length below the front edge, the height on the left and the depth beside the right bottom edge."""
    x, y, z = at
    dim(c, P(x, y, z, o), P(x + l, y, z, o), tl, "below")
    dim(c, P(x, y, z, o), P(x, y, z + h, o), th, "left")
    dim(c, P(x + l, y, z, o), P(x + l, y + w, z, o), tw, "below right")
