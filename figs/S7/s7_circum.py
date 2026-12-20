"""Helpers for the figures of S7, Chapter 8 (how far around a circle). It has no @figure, so it draws nothing by
itself, and its name does not start with "_", so only the figures of Chapter 8 that import it depend on it.

PI is the 3.14 of the book; circ() gives the points of a circle, length() the length of a polyline, ngon() the
corners of a regular polygon, wheel() draws a wheel with spokes, ruler() a ruler in centimetres and dim() writes a
length at the middle of a segment. The figures assert their lengths with length() against PI x d.

Look: outlines in ink, fills in tints of the accent, the circumference drawn in the accent, helper lines dashed,
so the picture reads in grey. Labels at 10 pt.
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

PI = 3.14
LINE = 0.9
THIN = 0.35
RIM = 1.4
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
PALE = tint("muted", 0.88)


def kid(c, size: str = "normalsize"):
    return sk.kid(c, size)


def circ(c0, r, a0=0.0, a1=360.0, n=180):
    """Points of the arc of the circle (c0, r) from a0 to a1 degrees, counterclockwise, ends included."""
    return [(c0[0] + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             c0[1] + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def length(ps, closed=False):
    """The length of the polyline through ps (closed: back to the start)."""
    qs = ps + ps[:1] if closed else ps
    return sum(math.dist(p, q) for p, q in zip(qs, qs[1:]))


def ngon(c0, r, n, a0=90.0):
    """The corners of the regular polygon with n sides inside the circle (c0, r), the first at angle a0."""
    return [(c0[0] + r * math.cos(math.radians(a0 + 360 * k / n)),
             c0[1] + r * math.sin(math.radians(a0 + 360 * k / n))) for k in range(n)]


def wheel(c, c0, r, spokes=8, a0=90.0, fill=LIGHT, mark=None):
    """A wheel: a tyre (thick circle), a hub and spokes. mark is the angle of a chalk dot on the tyre."""
    c.circle(c0, r, color="ink", width=RIM, fill=fill)
    c.circle(c0, 0.82 * r, color="ink", width=THIN)
    for k in range(spokes):
        a = math.radians(a0 + 360 * k / spokes)
        c.segment(c0, (c0[0] + 0.82 * r * math.cos(a), c0[1] + 0.82 * r * math.sin(a)), color="muted", width=THIN)
    c.circle(c0, 0.08 * r, color="ink", width=THIN, fill="white")
    if mark is not None:
        a = math.radians(mark)
        c.point((c0[0] + r * math.cos(a), c0[1] + r * math.sin(a)), r=2.8, color="accent")


def ruler(c, lo=0, hi=10, u=1.0, at=(0.0, 0.0), h=0.6, unit="cm", size="normalsize", every=1, mm=True):
    """A ruler from lo to hi centimetres; u is the drawing length of 1 cm; the top edge is at y = at[1] and the
    ticks hang down from it. Gives back the map from centimetres to x."""
    x0, y0 = at

    def X(cm):
        return x0 + (cm - lo) * u

    c.polygon([(X(lo) - 0.45, y0 - h), (X(hi) + 0.45, y0 - h), (X(hi) + 0.45, y0), (X(lo) - 0.45, y0)], fill=PALE,
              width=LINE)
    steps = (hi - lo) * (10 if mm else 1)
    for k in range(steps + 1):
        v = lo + k / (10 if mm else 1)
        big = (k % 10 == 0) if mm else True
        # short ticks, so that the numbers under the long ones stay inside the ruler
        t = 0.33 if big else (0.22 if k % 5 == 0 else 0.13)
        c.segment((X(v), y0), (X(v), y0 - t * h), color="ink", width=0.6 if big else 0.3)
        if big and round(v) % every == 0:
            c.label((X(v), y0 - 0.33 * h), str(round(v)), pos="below", size=size, gap=0.3)
    if unit:
        c.text((X(hi) + 0.55, y0 - 0.5 * h), unit, pos="right", size=size)
    return X


def dim(c, p, q, text, pos, size="normalsize"):
    """Write `text` at the middle of the segment pq, on the side `pos`."""
    c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), text, pos=pos, size=size)


def span(c, p, q, text, off=(0.0, -0.4), pos="below", size="normalsize"):
    """A double arrow from p to q, moved by off, with `text` at its middle: the length of a stretch."""
    a = (p[0] + off[0], p[1] + off[1])
    b = (q[0] + off[0], q[1] + off[1])
    c.path([a, b], color="ink", width=0.6, arrow="<->")
    c.segment(p, a, color="muted", width=THIN, dash="dotted")
    c.segment(q, b, color="muted", width=THIN, dash="dotted")
    dim(c, a, b, text, pos, size)
