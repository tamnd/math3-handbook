"""Helpers for the figures of S7, Chapter 2 (Measuring angles). It has no @figure, so it draws nothing by itself, and
its name does not start with "_", so only the figures of Chapter 2 that import it depend on it.

polar() gives the point at a distance and a direction from a centre. arm() draws one arm of an angle. protractor()
draws a half round protractor with its base line, its centre mark and two rings of numbers: the outer ring counts
from 0 on the left, the inner ring counts from 0 on the right, as on the protractors in shops. reading() gives the
two numbers that the rings show in a direction, so that a figure can assert what the text reads.

Look: outlines in ink, the protractor in a light tint of the accent, the arms of the angles in ink at 1 pt, the
marks of the angles in the accent. Labels at 12 pt (kid size).
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.8
THIN = 0.5
ARM = 1.0
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
PALE = tint("accent", 0.93)


def kid(c, size: str = "large"):
    return sk.kid(c, size)


def polar(centre, r, deg):
    """The point at the distance r from centre, in the direction deg (counterclockwise from the right)."""
    a = math.radians(deg)
    return (centre[0] + r * math.cos(a), centre[1] + r * math.sin(a))


def arm(c, v, deg, length, color="ink", width=ARM, dash="solid", dot=False):
    """One arm of an angle: the segment from the vertex v in the direction deg. Gives back its far end."""
    end = polar(v, length, deg)
    c.segment(v, end, color=color, width=width, dash=dash)
    if dot:
        c.point(end, r=1.5)
    return end


def reading(deg):
    """The numbers of the two rings in the direction deg (0 to 180): (outer, inner). The outer ring counts from the
    left end of the base line, the inner ring from the right end."""
    assert 0 <= deg <= 180
    return round(180 - deg), round(deg)


def protractor(c, centre, R, every=10, numbers=True, inner=True, fill=LIGHT, size="scriptsize", base=True,
               opacity=None):
    """A protractor with the middle of its base line at centre and radius R (in the units of the canvas).

    It has a tick at each 5 degrees, a long tick at each 10 degrees and numbers at each `every` degrees on the
    outer ring (from the left) and on the inner ring (from the right, in grey). With an opacity below 1 the tool is
    clear plastic: the arms drawn before it show through. Gives back the radius of the two rings of numbers."""
    cx, cy = centre
    pts = [polar(centre, R, d) for d in range(0, 181, 2)]
    c.polygon(pts, fill=fill, width=LINE, opacity=opacity)
    c.arc(centre, 0.32 * R, 0, 180, color="ink", width=0.35)
    for d in range(0, 181, 5):
        t = 0.11 * R if d % 10 == 0 else 0.06 * R
        c.segment(polar(centre, R, d), polar(centre, R - t, d), width=0.35)
    r_out, r_in = 0.83 * R, 0.66 * R
    if numbers:
        for d in range(0, 181, every):
            outer, inn = reading(d)
            up = 0.07 * R if d in (0, 180) else 0.0           # the end numbers sit a little above the base line
            p = polar(centre, r_out, d)
            c.text((p[0], p[1] + up), str(outer), size=size)
            if inner:
                q = polar(centre, r_in, d)
                c.text((q[0], q[1] + up), str(inn), size=size, color="muted")
    if base:
        c.segment(polar(centre, R, 180), polar(centre, R, 0), width=LINE)
    c.segment(centre, (cx, cy + 0.12 * R), width=0.5)
    c.point(centre, r=1.5)
    return r_out, r_in


def wedge(c, v, d0, d1, r, fill, color=None, width=THIN):
    """A filled sector at v from the direction d0 to d1 (counterclockwise) of radius r: the mark of a torn corner."""
    if d1 < d0:
        d1 += 360
    n = max(2, int((d1 - d0) / 3))
    pts = [v] + [polar(v, r, d0 + (d1 - d0) * k / n) for k in range(n + 1)]
    c.polygon(pts, fill=fill, color=color, width=width)


def direction(p, q):
    """The direction in degrees (0 to 360) from p to q."""
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) % 360


def apex(a, b, da, db):
    """The third corner of a triangle on the base from a to b (left to right) with the angles da at a and db at b."""
    ta, tb = math.tan(math.radians(da)), math.tan(math.radians(db))
    base = b[0] - a[0]
    x = base * tb / (ta + tb)
    return (a[0] + x, a[1] + x * ta)


def deg(d):
    """The label of an angle of d degrees, in math."""
    return f"{d}^\\circ"


def chevron(c, p, color="ink", s=0.14, width=0.8):
    """The mark of a parallel line: a small arrowhead pointing to the right at p."""
    c.path([(p[0] - s, p[1] + s), p, (p[0] - s, p[1] - s)], color=color, width=width)
