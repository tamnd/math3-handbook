"""Helpers for the figures of S9, Chapter 11 (inverse proportion): rectangles of unit squares, whose area is the
product of two quantities, and the graph of y = c / x on a grid.

This module is imported only by the programs s9-ivp-*.py, so a change here draws only those figures again."""

from __future__ import annotations

from fractions import Fraction

from mhb.figlib import tint
from _s9 import nf

LINE = 0.8


def area_rect(c, w: int, h: int, at=(0, 0), unit: float = 0.3, fill=None, grid: bool = True, wname: str = "",
              hname: str = "", inside: str = "", size: str = "small"):
    """A rectangle of w by h unit squares with its lower left corner at `at`: the area model of the product w x h.
    wname goes under the bottom side and hname left of the left side. inside is a label in the middle. Gives back
    the area w * h."""
    x0, y0 = at
    W, H = w * unit, h * unit
    c.polygon([(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)], color="ink", width=LINE,
              fill=fill if fill is not None else tint("accent", 0.8))
    if grid:
        for i in range(1, w):
            c.path([(x0 + i * unit, y0), (x0 + i * unit, y0 + H)], color="muted", width=0.3)
        for j in range(1, h):
            c.path([(x0, y0 + j * unit), (x0 + W, y0 + j * unit)], color="muted", width=0.3)
    if wname:
        c.label((x0 + W / 2, y0), wname, pos="below", size=size, math=False, gap=3)
    if hname:
        c.label((x0, y0 + H / 2), hname, pos="left", size=size, math=False, gap=3)
    if inside:
        c.label((x0 + W / 2, y0 + H / 2), inside, pos="center", size=size, halo=True)
    return w * h


def inverse_points(k, xs):
    """The points (x, k / x) for x in xs, as Fractions, with a check that x * y = k for each one."""
    k = Fraction(k)
    pts = [(Fraction(x), k / Fraction(x)) for x in xs]
    for x, y in pts:
        assert x * y == k
    return pts


def grid_axes(c, xmax, ymax, xstep, ystep, sx: float, sy: float, xname: str = "", yname: str = "",
              size: str = "footnotesize"):
    """A light grid with axes from 0 to xmax and 0 to ymax, tick labels every xstep and ystep."""
    P = lambda x, y: (float(x) * sx, float(y) * sy)  # noqa: E731
    nx, ny = round(xmax / xstep), round(ymax / ystep)
    for i in range(nx + 1):
        c.path([P(i * xstep, 0), P(i * xstep, ymax)], color="light", width=0.4, layer=0)
    for j in range(ny + 1):
        c.path([P(0, j * ystep), P(xmax, j * ystep)], color="light", width=0.4, layer=0)
    c.path([P(0, 0), (xmax * sx + 0.4, 0)], color="ink", width=0.5, arrow="->")
    c.path([P(0, 0), (0, ymax * sy + 0.4)], color="ink", width=0.5, arrow="->")
    for i in range(1, nx + 1):
        c.label(P(i * xstep, 0), nf(Fraction(i * xstep).limit_denominator(1000)), pos="below", size=size, gap=2.5)
    for j in range(1, ny + 1):
        c.label(P(0, j * ystep), nf(Fraction(j * ystep).limit_denominator(1000)), pos="left", size=size, gap=2.5)
    c.label(P(0, 0), "0", pos="below left", size=size, gap=2.5)
    if xname:
        c.text((xmax * sx / 2, -0.75), xname, pos="center", size="small")
    if yname:
        c.text((0, ymax * sy + 0.75), yname, pos="right", size="small")
    return P


def inverse_graph(c, k, xs, xmax, ymax, xstep, ystep, sx: float = 1.0, sy: float = 1.0, xname: str = "",
                  yname: str = "", curve: bool = True, marked=(), labels=(), rects=()):
    """The graph of y = k / x on a grid: the points (x, k / x) for x in xs, the curve through them inside the window
    (sampled, cut where y > ymax), and for each index in rects the rectangle from 0 to the point, tinted, whose area
    is k. labels: the indexes of the points that get the label (x, y). Gives back the points."""
    k = Fraction(k)
    pts = inverse_points(k, xs)
    P = grid_axes(c, xmax, ymax, xstep, ystep, sx, sy, xname, yname)
    for i in rects:
        x, y = pts[i]
        assert x * y == k
        c.polygon([P(0, 0), P(x, 0), P(x, y), P(0, y)], color="accent", width=0.5,
                  fill=tint("accent", 0.85), layer=0)
    if curve:
        x0 = float(k) / float(ymax)
        n = 160
        samples = [x0 + (float(xmax) - x0) * t / n for t in range(n + 1)]
        c.curve([P(x, float(k) / x) for x in samples], color="accent")
    for i, (x, y) in enumerate(pts):
        c.point(P(x, y), color="accent" if (not marked or i in marked) else "ink", r=2.2)
        if i in labels:
            c.label(P(x, y), f"({nf(x)},\\,{nf(y)})", pos="above right", size="footnotesize")
    return pts
