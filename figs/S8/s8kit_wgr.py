"""The kit of S8, Chapter 9 (Which graph tells the story?). It has no figure of its own.

Helpers on a Canvas of mhb.figlib, in the units of the canvas (about a centimetre at print size).

    check    stops the build when a computed number is not the expected one
    SLICE    the fill colours of the slices and bars: light tints of the series colours, in their fixed order
    pie      a pie chart: slices from the top, going clockwise, with a label in each slice or outside it
    bars     a bar graph with a scale that starts at `lo` (0 for a fair graph), names under the bars
    line     a line graph with a scale from `lo`, names under the points
    frame    a light rounded box round a small graph, with a title over it
"""

from __future__ import annotations

import math
from fractions import Fraction

from mhb.figlib import style, tint

SLICE = [tint(f"series{i}", 0.55) for i in range(1, 6)]
THIN = 0.5


def check(what: str, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def angles(counts) -> list[Fraction]:
    """The angle of each slice in degrees, exact."""
    total = sum(counts)
    return [Fraction(360 * k, total) for k in counts]


def _pt(at, r, a):
    return (at[0] + r * math.cos(math.radians(a)), at[1] + r * math.sin(math.radians(a)))


def pie(c, counts, labels=None, at=(0, 0), r: float = 1.2, outside=None, fills=None, size: str = "footnotesize",
        start: float = 90, inner: float = 0.6, gap: float = 3.0, edge: str = "white"):
    """Slices for the counts, from `start` degrees and clockwise. labels[i] goes in slice i at inner * r from the
    centre; outside[i], if given, goes just outside the circle. Gives back the (from, to) angle of each slice."""
    fills = fills or SLICE
    out = []
    a = start
    for i, ang in enumerate(angles(counts)):
        b = a - float(ang)
        n = max(2, int(abs(float(ang)) / 3))
        pts = [at] + [_pt(at, r, a + (b - a) * k / n) for k in range(n + 1)]
        c.polygon(pts, color=edge, width=0.9, fill=fills[i % len(fills)])
        mid = (a + b) / 2
        if labels and labels[i]:
            c.label(_pt(at, inner * r, mid), labels[i], pos="center", size=size, math=False)
        if outside and outside[i]:
            c.label(_pt(at, r, mid), outside[i], pos=mid, size=size, math=False, gap=gap)
        out.append((a, b))
        a = b
    c.circle(at, r, color="ink", width=THIN)
    return out


def bars(c, values, names, at=(0, 0), w: float = 0.55, gap: float = 0.45, lo: float = 0, step: float = 1,
         top: float | None = None, uy: float = 0.1, ticks=None, fills=None, size: str = "footnotesize",
         title: str = "", grid: bool = True, every: int = 1):
    """A bar graph. One unit of the data is uy canvas units, and the scale starts at lo (put at the axis). ticks, if
    given, are (value, height) pairs for a scale with uneven steps. Gives back the x of the middle of each bar and the
    right end of the axis."""
    x0, y0 = at
    top = top if top is not None else max(values)
    right = x0 + gap + len(values) * (w + gap)
    if ticks is None:
        n = int(round((top - lo) / step))
        ticks = [(lo + k * step, (k * step) * uy) for k in range(n + 1)]
    for k, (v, h) in enumerate(ticks):
        if grid and k:
            c.path([(x0, y0 + h), (right, y0 + h)], color="light", width=style.GRID, layer=0)
        c.path([(x0 - 0.08, y0 + h), (x0, y0 + h)], color="ink", width=style.AXIS)
        if k % every == 0:
            c.label((x0 - 0.08, y0 + h), f"{v:g}", pos="left", size=size, gap=1.6)
    hmax = ticks[-1][1]
    c.path([(x0, y0), (x0, y0 + hmax + 0.25)], color="ink", width=style.AXIS)
    c.path([(x0, y0), (right, y0)], color="ink", width=style.AXIS)
    mids = []
    fills = fills or [SLICE[0]]
    for i, v in enumerate(values):
        x = x0 + gap + i * (w + gap)
        h = _height(v, lo, uy, ticks)
        c.polygon([(x, y0), (x + w, y0), (x + w, y0 + h), (x, y0 + h)], color="ink", width=THIN,
                  fill=fills[i % len(fills)])
        c.label((x + w / 2, y0), names[i], pos="below", size=size, math=False, gap=2.0)
        mids.append(x + w / 2)
    if title:
        c.label(((x0 + right) / 2, y0 + hmax + 0.3), title, pos="above", size=size, math=False, gap=2)
    return mids, right


def _height(v, lo, uy, ticks):
    """The height of the value v: straight from lo with uy per unit, or between the ticks of an uneven scale."""
    even = all(abs(h - (tv - lo) * uy) < 1e-9 for tv, h in ticks)
    if even:
        return (v - lo) * uy
    for (va, ha), (vb, hb) in zip(ticks, ticks[1:]):
        if va <= v <= vb:
            return ha + (hb - ha) * (v - va) / (vb - va)
    raise ValueError(f"{v} is off the scale")


def line(c, values, names, at=(0, 0), dx: float = 0.6, lo: float = 0, step: float = 1, top: float | None = None,
         uy: float = 0.1, size: str = "footnotesize", every: int = 1, color: str = "series1"):
    """A line graph of the values, one point every dx, with a scale from lo."""
    x0, y0 = at
    top = top if top is not None else max(values)
    n = int(round((top - lo) / step))
    right = x0 + dx * (len(values) + 0.3)
    for k in range(n + 1):
        h = k * step * uy
        if k:
            c.path([(x0, y0 + h), (right, y0 + h)], color="light", width=style.GRID, layer=0)
        if k % every == 0:
            c.label((x0, y0 + h), f"{lo + k * step:g}", pos="left", size=size, gap=1.6)
    c.path([(x0, y0), (x0, y0 + n * step * uy + 0.25)], color="ink", width=style.AXIS)
    c.path([(x0, y0), (right, y0)], color="ink", width=style.AXIS)
    pts = [(x0 + dx * (i + 0.6), y0 + (v - lo) * uy) for i, v in enumerate(values)]
    c.path(pts, color=color, width=1.1)
    for p, nm in zip(pts, names, strict=True):
        c.point(p, r=1.9, color=color)
        c.label((p[0], y0), nm, pos="below", size=size, math=False, gap=2.0)
    return pts, right


def frame(c, x0, y0, x1, y1, title: str = "", size: str = "footnotesize"):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="light", width=0.6)
    if title:
        c.label(((x0 + x1) / 2, y1), title, pos="below", size=size, math=False, gap=3)
