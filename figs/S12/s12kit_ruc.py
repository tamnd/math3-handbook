"""Helpers for the figures of S12 Chapter 3, constructions with ruler and compasses. It has no @figure, so it draws
nothing by itself, and its name does not start with _, so a change here draws again only the figures that import it.

    dist, polar, angle_at       the length of a segment, a point at a distance in a direction, the size of an angle
    meet                        the crossings of two circles, the left one first as you look from the first centre
    meet_line                   the crossings of a circle with the line through two points, in the order of the line
    foot, cross                 the foot of a perpendicular; the crossing of two lines given by a point and a direction
    trace                       a short arc of a circle around a point of it: the mark that compasses leave
    name                        a point with its letter, set clear of the arcs
    draw_triangle               a triangle filled with a light tint, with an outline in ink

Look: the given parts and the results in ink, the marks of the compasses in the accent, helper lines muted and
dashed, a finished triangle in a light tint of the accent.
"""

from __future__ import annotations

import math

from mhb.figlib import tint

FILL = tint("accent", 0.85)
PALE = tint("accent", 0.93)
ARC = 0.6


def dist(p, q) -> float:
    return math.hypot(q[0] - p[0], q[1] - p[1])


def polar(c, r: float, deg: float):
    """The point at the distance r from c in the direction deg degrees, counterclockwise from east."""
    t = math.radians(deg)
    return (c[0] + r * math.cos(t), c[1] + r * math.sin(t))


def heading(p, q) -> float:
    """The direction from p to q in degrees."""
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def angle_at(v, a, b) -> float:
    """The size of the angle at v between the rays toward a and b, in degrees, from 0 to 180."""
    d = abs(heading(v, a) - heading(v, b)) % 360
    return min(d, 360 - d)


def meet(c1, r1: float, c2, r2: float) -> list:
    """The points where the circle (c1, r1) meets the circle (c2, r2): two points, the one on the left of the
    direction c1 to c2 first; one point when they touch; none when they do not meet."""
    d = dist(c1, c2)
    if d > r1 + r2 + 1e-9 or d < abs(r1 - r2) - 1e-9 or d == 0:
        return []
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0.0))
    ux, uy = (c2[0] - c1[0]) / d, (c2[1] - c1[1]) / d
    m = (c1[0] + a * ux, c1[1] + a * uy)
    if h < 1e-9:
        return [m]
    return [(m[0] - h * uy, m[1] + h * ux), (m[0] + h * uy, m[1] - h * ux)]


def meet_line(c, r: float, p, q) -> list:
    """The points where the circle (c, r) meets the line through p and q, in the order from p toward q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    fx, fy = p[0] - c[0], p[1] - c[1]
    a, b, k = dx * dx + dy * dy, 2 * (fx * dx + fy * dy), fx * fx + fy * fy - r * r
    disc = b * b - 4 * a * k
    if disc < -1e-9:
        return []
    s = math.sqrt(max(disc, 0.0))
    ts = sorted({round((-b - s) / (2 * a), 12), round((-b + s) / (2 * a), 12)})
    return [(p[0] + t * dx, p[1] + t * dy) for t in ts]


def foot(p, a, b):
    """The foot of the perpendicular from p to the line through a and b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def cross(p, a: float, q, b: float):
    """The point where the line through p in the direction a degrees meets the line through q in the direction b."""
    ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
    vx, vy = math.cos(math.radians(b)), math.sin(math.radians(b))
    den = ux * vy - uy * vx
    t = ((q[0] - p[0]) * vy - (q[1] - p[1]) * vx) / den
    return (p[0] + t * ux, p[1] + t * uy)


def trace(cv, c, r: float, p, span: float = 22.0, color="accent"):
    """A short arc of the circle (c, r) around its point p: the mark that the compasses leave on the paper."""
    h = heading(c, p)
    cv.arc(c, r, h - span / 2, h + span / 2, color=color, width=ARC)


def name(cv, p, text: str, pos="auto", gap: float = 5.5):
    """A point with its letter set a little further off than usual, clear of the marks of the compasses."""
    cv.point(p)
    cv.label(p, text, pos=pos, gap=gap)


def draw_triangle(cv, pts, fill=FILL):
    cv.polygon(pts, fill=fill, color="ink", width=0.8)
