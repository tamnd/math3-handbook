"""Helpers for the figures of S7, Chapter 3 (triangles and quadrilaterals). It has no @figure, so it draws nothing by
itself, and its name does not start with "_", so only the figures of Chapter 3 that import it depend on it.

polar() gives the point at a distance and a direction from a vertex, and regular() the corners of a regular polygon.
QUADS holds the six named four sided shapes of Section 4, each with the marks that tell its family: which sides are
equal, which sides are parallel and which corners are right angles. marked() draws one of them with its marks.

Look: outlines in ink, the marks in ink, fills in tints of the accent, so the picture reads in grey. Labels at 12 pt
(kid size) or 10 pt where a figure has many small parts.
"""

from __future__ import annotations

import math

from mhb.figlib import tint
from mhb.figlib import school as sk

LINE = 0.9
THIN = 0.5
SHADE = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
PAPER = tint("muted", 0.88)

RH = math.sqrt(0.5 ** 2 + 1.0)     # the side of the rhombus: its slanted side goes 0.5 across and 1 up

# The six shapes of the family, corners anticlockwise from the lower left. Each entry: the corners, the equal mark
# count of each side (0 for none), the parallel mark count of each side (0 for none), the corners with a right angle.
# Side i runs from corner i to corner i + 1.
QUADS = {
    "trapezoid": ([(0.0, 0.0), (2.0, 0.0), (1.55, 1.0), (0.3, 1.0)], [0, 0, 0, 0], [1, 0, 1, 0], []),
    "parallelogram": ([(0.0, 0.0), (1.45, 0.0), (1.95, 1.0), (0.5, 1.0)], [1, 2, 1, 2], [1, 2, 1, 2], []),
    "rhombus": ([(0.0, 0.0), (RH, 0.0), (RH + 0.5, 1.0), (0.5, 1.0)], [1, 1, 1, 1], [1, 2, 1, 2], []),
    "kite": ([(0.7, 0.0), (1.4, 1.0), (0.7, 1.4), (0.0, 1.0)], [1, 2, 2, 1], [0, 0, 0, 0], []),
    "rectangle": ([(0.0, 0.0), (1.9, 0.0), (1.9, 1.05), (0.0, 1.05)], [1, 2, 1, 2], [1, 2, 1, 2], [0, 1, 2, 3]),
    "square": ([(0.0, 0.0), (1.15, 0.0), (1.15, 1.15), (0.0, 1.15)], [1, 1, 1, 1], [1, 2, 1, 2], [0, 1, 2, 3]),
}


def kid(c, size: str = "large"):
    return sk.kid(c, size)


def polar(v, r, deg):
    """The point at distance r from v in the direction deg (degrees, anticlockwise from the right)."""
    a = math.radians(deg)
    return (v[0] + r * math.cos(a), v[1] + r * math.sin(a))


def regular(centre, r, n, start=90.0):
    """The n corners of a regular polygon with its corners on the circle of radius r about centre, anticlockwise."""
    return [polar(centre, r, start + 360.0 * k / n) for k in range(n)]


def shift(pts, dx, dy, s=1.0):
    """The points pts scaled by s about the origin and then moved by (dx, dy)."""
    return [(dx + s * x, dy + s * y) for x, y in pts]


def side(pts, i):
    return pts[i], pts[(i + 1) % len(pts)]


def length(p, q):
    return math.dist(p, q)


def is_parallel(p, q, r, s, tol=1e-9):
    """Whether the segment pq is parallel to the segment rs (the cross product of the two directions is zero)."""
    return abs((q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])) < tol


def corner(pts, i):
    """The angle in degrees inside the polygon pts (anticlockwise) at corner i."""
    v, a, b = pts[i], pts[(i + 1) % len(pts)], pts[i - 1]
    d = math.degrees(math.atan2(b[1] - v[1], b[0] - v[0]) - math.atan2(a[1] - v[1], a[0] - v[0])) % 360
    return d


def check_marks(name):
    """Assert that the marks of QUADS[name] tell the truth: sides with one equal count have one length, sides with
    one parallel count are parallel, and the right corners are 90 degrees."""
    pts, eq, par, right = QUADS[name]
    for g in set(eq) - {0}:
        ls = [length(*side(pts, i)) for i in range(4) if eq[i] == g]
        assert max(ls) - min(ls) < 1e-6, (name, g, ls)
    for g in set(par) - {0}:
        ss = [side(pts, i) for i in range(4) if par[i] == g]
        assert len(ss) == 2 and is_parallel(*ss[0], *ss[1]), (name, g)
    for i in right:
        assert abs(corner(pts, i) - 90) < 1e-6, (name, i)
    assert abs(sum(corner(pts, i) for i in range(4)) - 360) < 1e-6


def rightward(p, q):
    """The ends of the segment pq in order from left to right (or from bottom to top if it stands upright)."""
    if q[0] < p[0] - 1e-9 or (abs(q[0] - p[0]) < 1e-9 and q[1] < p[1]):
        return q, p
    return p, q


def chevrons(c, p, q, n=1, s=0.1, at=0.5, width=0.7, color="ink"):
    """n small arrow heads on the segment pq, all pointing to the right (or up): the mark of parallel sides. `at` is
    the place of the mark as a fraction of the way from the left (or lower) end."""
    p, q = rightward(p, q)
    d = length(p, q)
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    nx, ny = -uy, ux
    for k in range(n):
        t = at * d + (k - (n - 1) / 2) * 0.9 * s
        m = (p[0] + t * ux, p[1] + t * uy)
        c.path([(m[0] - s * ux + s * nx, m[1] - s * uy + s * ny), m,
                (m[0] - s * ux - s * nx, m[1] - s * uy - s * ny)], color=color, width=width)


def ticks(c, p, q, n=1, s=0.09, at=0.5, width=0.7, color="ink"):
    """n short strokes across the segment pq a fraction `at` of the way from its left (or lower) end: the mark of
    equal lengths."""
    p, q = rightward(p, q)
    d = length(p, q)
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    nx, ny = -uy, ux
    for k in range(n):
        t = at * d + (k - (n - 1) / 2) * 0.07
        m = (p[0] + t * ux, p[1] + t * uy)
        c.segment((m[0] - s * nx, m[1] - s * ny), (m[0] + s * nx, m[1] + s * ny), color=color, width=width)


def square_mark(c, pts, i, s=0.16, color="ink", width=0.6):
    """The small square that marks a right angle at corner i of the polygon pts."""
    v, a, b = pts[i], pts[(i + 1) % len(pts)], pts[i - 1]
    da, db = length(v, a), length(v, b)
    p = (v[0] + s * (a[0] - v[0]) / da, v[1] + s * (a[1] - v[1]) / da)
    q = (v[0] + s * (b[0] - v[0]) / db, v[1] + s * (b[1] - v[1]) / db)
    c.path([p, (p[0] + q[0] - v[0], p[1] + q[1] - v[1]), q], color=color, width=width)


def corner_arc(c, pts, i, r=0.22, n=1, color="accent", width=0.8):
    """n arcs inside corner i of the polygon pts: the mark of an angle (equal counts mean equal angles)."""
    v, a, b = pts[i], pts[(i + 1) % len(pts)], pts[i - 1]
    d0 = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0]))
    d1 = d0 + corner(pts, i)
    for k in range(n):
        rr = r + 0.06 * k
        c.path([polar(v, rr, d0 + (d1 - d0) * t / 24) for t in range(25)], color=color, width=width)


def marked(c, name, dx=0.0, dy=0.0, s=1.0, fill=LIGHT, marks=True, width=LINE):
    """Draw the shape QUADS[name] scaled by s and moved by (dx, dy), with its equal, parallel and right marks."""
    pts0, eq, par, right = QUADS[name]
    pts = shift(pts0, dx, dy, s)
    c.polygon(pts, fill=fill, color="ink", width=width)
    if marks:
        for i in range(4):
            p, q = side(pts, i)
            if eq[i]:
                ticks(c, p, q, n=eq[i], at=0.3 if par[i] else 0.5)
            if par[i]:
                chevrons(c, p, q, n=par[i], at=0.68 if eq[i] else 0.5)
        for i in right:
            square_mark(c, pts, i)
    return pts


def box(c, x0, y0, x1, y1, fill="white", color="ink", width=0.6):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=fill, color=color, width=width)


def frame(c, x0, y0, x1, y1):
    """Invisible corners, so that panels drawn at one scale keep one frame."""
    for p in ((x0, y0), (x1, y1)):
        c.segment(p, p, color="white", width=0.1)
