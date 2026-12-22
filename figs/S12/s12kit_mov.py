"""Helpers for the figures of S12 Chapter 4, Slides, flips and turns. It has no @figure, so it draws nothing by
itself, and its name does not start with _, so a change here draws again only the figures that import it.

    FLAG                       the corners of a small flag with no line of symmetry and no turn symmetry
    slide, flip, turn          the three moves of the chapter, as functions of a point
    area, dist, sides          the signed area of a polygon, the distance of two points, the sides of a polygon
    same_sides                 True when two polygons have the same sides in the same order
    draw_shape                 a polygon, light for the start and in the accent for the image
    mirror                     a dashed mirror line through two points
    plane                      the coordinate plane on squared paper

Look: the start in a light tint with a thin outline, the image in the accent, construction lines muted and dashed.
"""

from __future__ import annotations

import math

from mhb.figlib import FILL, fmt, tint

LINE = 0.8
START = tint("accent", 0.85)
IMAGE = tint("accent", 0.45)
MIDDLE = tint("accent", 0.7)

# a pole from (0, 0) to (0, 2), and a flag from (0, 2) to (1.2, 1.6) to (0, 1.2); no line or turn maps it to itself
FLAG = [(0.0, 0.0), (0.15, 0.0), (0.15, 1.2), (1.2, 1.6), (0.15, 2.0), (0.0, 2.0)]


def slide(p, v):
    """The slide by the arrow v = (a, b): (x, y) goes to (x + a, y + b)."""
    return (p[0] + v[0], p[1] + v[1])


def flip(p, a, b):
    """The flip in the line through the points a and b: the foot of the perpendicular from p, and as far again."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    fx, fy = a[0] + t * dx, a[1] + t * dy
    return (2 * fx - p[0], 2 * fy - p[1])


def turn(p, c, deg):
    """The turn about c through deg degrees, counterclockwise."""
    t = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(t) - y * math.sin(t), c[1] + x * math.sin(t) + y * math.cos(t))


def dist(p, q) -> float:
    return math.hypot(q[0] - p[0], q[1] - p[1])


def area(pts) -> float:
    """The signed area of a polygon: positive when the corners go counterclockwise."""
    s = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        s += x0 * y1 - x1 * y0
    return s / 2


def sides(pts) -> list[float]:
    return [dist(p, q) for p, q in zip(pts, pts[1:] + pts[:1])]


def same_sides(pts, img) -> bool:
    return all(abs(a - b) < 1e-9 for a, b in zip(sides(pts), sides(img)))


def close(p, q) -> bool:
    return dist(p, q) < 1e-9


def draw_shape(c, pts, image: bool = False, fill=None):
    c.polygon(pts, fill=fill or (IMAGE if image else START), color=None, layer=FILL)    # under the axes
    c.polygon(pts, color="ink", width=LINE)


def mirror(c, p, q, label: str | None = None, pos="auto"):
    """The mirror line as a dashed segment from p to q, with an optional label at q."""
    c.segment(p, q, color="muted", dash="dashed")
    if label:
        c.label(q, label, pos=pos)


def plane(c, x0: int, x1: int, y0: int, y1: int, halo=(), bare=(), yabove: bool = False):
    """The coordinate plane on squared paper from x0 to x1 and y0 to y1, with a tick and a number at each whole
    number. The axes go half a square past the last numbers, so that the letters x and y stand clear of them.
    halo names the numbers that a line crosses, as "x4", "y-1" or "0": they get a white halo. bare names the numbers
    that a shape covers: they are left out (the tick stays). A number on a tinted shape gets no halo, because the
    halo would show as a white box there. yabove=True puts the letter y above the arrow tip, where the plane is too
    small for it to stand at the left of the tip, clear of the top number."""
    c.grid(x0, x1, y0, y1)
    xs, ys = range(x0, x1 + 1), range(y0, y1 + 1)
    c.axes(x0, x1 + 0.5, y0, y1 + 0.5, xticks=xs, yticks=ys, xticklabels=[""] * len(xs), yticklabels=[""] * len(ys),
           ylabel="" if yabove else "y", zero="")
    if x0 < 0 and y0 < 0:
        c.label((0, 0), "0", pos="below left", size="footnotesize", gap=2.6, halo="0" in halo)
    if yabove:
        c.label((0, y1 + 0.85), "y", pos="above", gap=2)
    for x in xs:
        if not (x == 0 and y0 < 0) and f"x{x}" not in bare:
            c.label((x, 0), fmt(x), pos="below", size="footnotesize", gap=2.6, halo=f"x{x}" in halo)
    for y in ys:
        if not (y == 0 and x0 < 0) and f"y{y}" not in bare:
            c.label((0, y), fmt(y), pos="left", size="footnotesize", gap=2.6, halo=f"y{y}" in halo)
