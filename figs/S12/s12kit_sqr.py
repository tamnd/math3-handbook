"""Helpers for the figures of S12, Chapter 7 (squares and square roots). It has no @figure, so it draws nothing by
itself, and its name does not start with _, so a change here draws again only the figures that import it.

    LIGHT, MID, DARK        three tints of the accent: a start, a part that the text names, a result
    square                  a square with its corner at (x, y), with a grid of unit squares when grid > 0
    ruler                   a straight line with ticks at chosen points and a label under each tick
    cube                    a cube in an oblique drawing: the front, the top and the right side, with unit cells
    root_between            the whole number n with n^2 <= a < (n + 1)^2
    squeeze                 the decimal bounds of sqrt(a) with a given number of digits after the point

Look: shapes in a light tint with a thin outline, the part that the text names in the accent, helpers muted.
"""

from __future__ import annotations

from mhb.figlib import tint

LINE = 0.8
LIGHT = tint("accent", 0.85)
MID = tint("accent", 0.6)
DARK = tint("accent", 0.35)
DEPTH = (0.45, 0.3)       # the oblique direction of one unit of depth


def square(c, x, y, s, fill=LIGHT, grid=0.0, color="ink"):
    """A square of side s with its lower left corner at (x, y). With grid > 0, light lines cut it into cells of that
    side."""
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color=color, width=LINE)
    if grid > 0:
        n = round(s / grid)
        for k in range(1, n):
            c.segment((x + k * grid, y), (x + k * grid, y + s), color="muted", width=0.35)
            c.segment((x, y + k * grid), (x + s, y + k * grid), color="muted", width=0.35)


def ruler(c, x0, x1, y, marks, labels, size="footnotesize", above=False):
    """A line from x0 to x1 at height y, with a tick at each x of `marks` and the matching label under it (or over
    it, with above=True)."""
    c.segment((x0, y), (x1, y), color="ink", width=0.6)
    for x, t in zip(marks, labels):
        c.segment((x, y - 0.08), (x, y + 0.08), color="ink", width=0.6)
        if t:
            c.label((x, y), t, pos="above" if above else "below", size=size, gap=3)


def cube(c, x, y, s, fill=LIGHT, cells=True):
    """A cube of edge s, drawn with its front face at (x, y) to (x + s, y + s) and its depth along DEPTH. With
    cells=True, each visible face is cut into unit squares."""
    dx, dy = DEPTH[0] * s, DEPTH[1] * s
    front = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
    top = [(x, y + s), (x + s, y + s), (x + s + dx, y + s + dy), (x + dx, y + s + dy)]
    side = [(x + s, y), (x + s + dx, y + dy), (x + s + dx, y + s + dy), (x + s, y + s)]
    c.polygon(front, fill=fill, color="ink", width=LINE)
    c.polygon(top, fill=tint("accent", 0.92), color="ink", width=LINE)
    c.polygon(side, fill=tint("accent", 0.75), color="ink", width=LINE)
    if not cells:
        return
    n = round(s)
    ux, uy = DEPTH
    for k in range(1, n):
        c.segment((x + k, y), (x + k, y + s), color="muted", width=0.35)
        c.segment((x, y + k), (x + s, y + k), color="muted", width=0.35)
        c.segment((x + k, y + s), (x + k + dx, y + s + dy), color="muted", width=0.35)
        c.segment((x + k * ux, y + s + k * uy), (x + s + k * ux, y + s + k * uy), color="muted", width=0.35)
        c.segment((x + s, y + k), (x + s + dx, y + k + dy), color="muted", width=0.35)
        c.segment((x + s + k * ux, y + k * uy), (x + s + k * ux, y + s + k * uy), color="muted", width=0.35)


def root_between(a: float) -> int:
    """The whole number n with n^2 <= a < (n + 1)^2, for a >= 0, found by counting up."""
    assert a >= 0
    n = 0
    while (n + 1) ** 2 <= a:
        n += 1
    return n


def squeeze(a: int, digits: int) -> tuple[float, float]:
    """The decimals lo and hi = lo + 10^-digits with lo^2 <= a < hi^2, computed in whole numbers."""
    scale = 10 ** digits
    n = root_between(a * scale * scale)
    return n / scale, (n + 1) / scale
