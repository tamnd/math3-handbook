"""Helpers for the figures of S7, Chapter 5 (Perimeter). It has no figure of its own, and its name does not start
with "_", so only the figures of Chapter 5 that import it depend on it.

rect() and grid() draw on square paper. perimeter() and area() measure a polygon from its corners, and
boundary() finds the unit edges around a set of grid cells, so that each figure can assert the numbers that its
caption and the text give. side_label() puts the length of a side outside a polygon whose corners go around
counterclockwise. walk() draws arrows along the sides, a little outside, for "walk around the shape". sticks()
draws unit edges as matchsticks. ruler() draws a ruler in centimetres.

Look: outlines in ink, fills in tints of the accent, so the picture reads in grey. Labels at 12 pt (kid size).
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.8
THIN = 0.5
BOLD = 1.6
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
PALE = tint("accent", 0.93)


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


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def sides(pts):
    """The lengths of the sides of the closed polygon pts, in order."""
    return [dist(p, q) for p, q in zip(pts, pts[1:] + pts[:1])]


def perimeter(pts):
    return sum(sides(pts))


def area(pts):
    """The area by the shoelace formula; positive when the corners go around counterclockwise."""
    return sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])) / 2


def offset(p, q, d):
    """The segment pq moved a distance d to its right (outside, for a counterclockwise polygon)."""
    L = dist(p, q)
    nx, ny = (q[1] - p[1]) / L, -(q[0] - p[0]) / L
    return (p[0] + d * nx, p[1] + d * ny), (q[0] + d * nx, q[1] + d * ny)


def side_label(c, p, q, text, size="", math_=True, gap=2.2):
    """The label of the side pq, outside a counterclockwise polygon, at the middle of the side."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ang = math.degrees(math.atan2(-(q[0] - p[0]), q[1] - p[1]))
    c.label((mx, my), text, pos=ang, size=size, math=math_, gap=gap)


def walk(c, pts, d=0.35, trim=0.25, color="accent", width=1.0):
    """Arrows along each side of a counterclockwise polygon, a distance d outside it, shortened at both ends."""
    for p, q in zip(pts, pts[1:] + pts[:1]):
        a, b = offset(p, q, d)
        L = dist(a, b)
        t = min(trim, L / 4)
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        c.arrow((a[0] + t * ux, a[1] + t * uy), (b[0] - t * ux, b[1] - t * uy), color=color, width=width)


def boundary(cells):
    """The unit edges around a set of grid cells (x, y): each edge that has a cell on one side only. An edge is
    ((x0, y0), (x1, y1))."""
    cells = set(cells)
    out = []
    for x, y in cells:
        if (x, y - 1) not in cells:
            out.append(((x, y), (x + 1, y)))
        if (x, y + 1) not in cells:
            out.append(((x, y + 1), (x + 1, y + 1)))
        if (x - 1, y) not in cells:
            out.append(((x, y), (x, y + 1)))
        if (x + 1, y) not in cells:
            out.append(((x + 1, y), (x + 1, y + 1)))
    return out


def cells_of(x0, y0, w, h):
    return [(x0 + i, y0 + j) for i in range(w) for j in range(h)]


def fill_cells(c, cells, fill=LIGHT, width=THIN, color="muted"):
    for x, y in cells:
        rect(c, x, y, x + 1, y + 1, fill=fill, color=color, width=width)


def outline_cells(c, cells, width=BOLD, color="ink"):
    """Draw the edges around the cells, thick. Gives back the number of unit edges."""
    edges = boundary(cells)
    for p, q in edges:
        c.segment(p, q, color=color, width=width)
    return len(edges)


def sticks(c, cells, color="ink", head="accent"):
    """The edges around the cells as matchsticks: a thick stick with a round head near one end."""
    edges = boundary(cells)
    for (x0, y0), (x1, y1) in edges:
        a = (x0 + 0.1 * (x1 - x0), y0 + 0.1 * (y1 - y0))
        b = (x1 - 0.1 * (x1 - x0), y1 - 0.1 * (y1 - y0))
        c.segment(a, b, color=color, width=2.2)
        c.circle(b, 0.09, fill=head, color=head)
    return len(edges)


def ruler(c, lo_mm=0, hi_mm=100, u=0.6, at=(0.0, 0.0), h=0.8, unit="cm", size="normalsize", every=1):
    """A ruler from lo_mm to hi_mm millimetres; u is the drawing length of 1 cm; the top edge is at y = at[1] and
    the ticks hang down from it. A number at every `every` centimetres. Gives back the map from mm to x."""
    assert lo_mm % 10 == 0 and hi_mm % 10 == 0 and lo_mm < hi_mm
    x0, y0 = at

    def X(mm):
        return x0 + (mm - lo_mm) * u / 10

    rect(c, X(lo_mm) - 0.25, y0 - h, X(hi_mm) + 0.25, y0, fill=LIGHT)
    for mm in range(lo_mm, hi_mm + 1):
        t = 0.4 if mm % 10 == 0 else (0.27 if mm % 5 == 0 else 0.16)
        c.segment((X(mm), y0), (X(mm), y0 - t * h / 0.8), color="ink", width=0.7 if mm % 10 == 0 else 0.35)
        if mm % (10 * every) == 0:
            c.label((X(mm), y0 - 0.42 * h / 0.8), str(mm // 10), pos="below", size=size, gap=0.5)
    if unit:
        c.text((X(hi_mm) + 0.3, y0 - 0.5 * h / 0.8), unit, pos="right", size=size)
    return X
