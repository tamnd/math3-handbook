"""Helpers for the figures of S7, Chapter 1 (points, lines and angles). It has no @figure, so it draws nothing by
itself, and its name does not start with "_", so only the figures of Chapter 1 that import it depend on it.

polar() gives the point at a distance and a direction (in degrees, counted anticlockwise from the right) from a
vertex. arc() gives the points of an arc, so that a turn can be drawn with an arrow head. arms() draws an angle as
two arms from a vertex with an arc between them. tester() draws the folded paper corner of Section 3, and robot()
the little robot of the game.

Look: outlines in ink, turns and the lines that matter in the accent colour, fills in tints of the accent, so the
picture reads in grey. Labels at 12 pt (kid size).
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
# the torn edge of the paper: the radius of the scrap in 36 directions, 10 degrees apart (made up, fixed)
TORN = [1.18, 1.22, 1.15, 1.25, 1.2, 1.12, 1.19, 1.26, 1.21, 1.14, 1.2, 1.24, 1.17, 1.23, 1.13, 1.2, 1.25, 1.16,
        1.21, 1.18, 1.24, 1.12, 1.2, 1.23, 1.15, 1.22, 1.19, 1.26, 1.13, 1.2, 1.24, 1.17, 1.21, 1.14, 1.23, 1.19]


def kid(c, size: str = "large"):
    return sk.kid(c, size)


def polar(v, r, deg):
    """The point at distance r from v in the direction deg (degrees, anticlockwise from the right)."""
    a = math.radians(deg)
    return (v[0] + r * math.cos(a), v[1] + r * math.sin(a))


def arc(v, r, d0, d1, n=48):
    """The points of the arc of radius r about v from direction d0 to direction d1 (either way round)."""
    return [polar(v, r, d0 + (d1 - d0) * t / n) for t in range(n + 1)]


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=LINE, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width, fill=fill, dash=dash)


def grid(c, x0, y0, nx, ny, cell=1.0, color="muted", width=0.4):
    """The lines of square paper: nx by ny cells of side `cell` from (x0, y0)."""
    for i in range(nx + 1):
        c.segment((x0 + i * cell, y0), (x0 + i * cell, y0 + ny * cell), color=color, width=width)
    for j in range(ny + 1):
        c.segment((x0, y0 + j * cell), (x0 + nx * cell, y0 + j * cell), color=color, width=width)


def dot(c, p, name=None, pos="auto"):
    c.point(p, r=2.0)
    if name:
        c.label(p, name, pos=pos)


def line_through(c, p, q, over=0.7, color="ink", width=LINE):
    """The line through p and q: drawn past both points, with an arrow head at each end."""
    d = math.dist(p, q)
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    a = (p[0] - over * ux, p[1] - over * uy)
    b = (q[0] + over * ux, q[1] + over * uy)
    c.path([a, b], color=color, width=width, arrow="<->")
    return a, b


def ray(c, p, q, over=0.7, color="ink", width=LINE):
    """The ray from p through q: it stops at p and goes on past q, with an arrow head."""
    d = math.dist(p, q)
    b = (q[0] + over * (q[0] - p[0]) / d, q[1] + over * (q[1] - p[1]) / d)
    c.path([p, b], color=color, width=width, arrow="->")
    return b


def arms(c, v, d0, d1, r=1.4, mark=0.45, color="ink", width=LINE, right=False, fill=None):
    """An angle: two arms of length r from the vertex v in the directions d0 and d1 (d0 < d1), and an arc between
    them (or the square mark of a right angle)."""
    assert d0 < d1
    a, b = polar(v, r, d0), polar(v, r, d1)
    if fill:
        c.polygon([v] + arc(v, mark, d0, d1), fill=fill, color=fill, width=0.1)
    if right:
        assert abs(d1 - d0 - 90) < 1e-9
        s = mark * 0.6
        p, q = polar(v, s, d0), polar(v, s, d1)
        c.path([p, (p[0] + q[0] - v[0], p[1] + q[1] - v[1]), q], color="accent", width=0.8)
    else:
        c.path(arc(v, mark, d0, d1), color="accent", width=0.9)
    c.segment(v, a, color=color, width=width)
    c.segment(v, b, color=color, width=width)
    c.point(v, r=1.6)
    return a, b


def tester_pts(v, s=1.0, turn=0.0):
    """The outline of the folded paper tester: the corner v, a quarter of the torn scrap, and back to v. The two
    folded edges leave v in the directions turn and turn + 90."""
    out = [v]
    for k in range(10):
        out.append(polar(v, s * TORN[k], turn + 10 * k))
    return out


def tester(c, v, s=1.0, turn=0.0, fill=PAPER, dash="solid"):
    pts = tester_pts(v, s, turn)
    c.polygon(pts, fill=fill, color="ink", width=0.7, dash=dash)
    return pts


def robot(c, p, heading=90, s=0.32):
    """The robot of the game: a round body and a pointed nose in the direction it faces."""
    c.circle(p, s, fill=SHADE, color="ink", width=0.7)
    nose = [polar(p, s * 1.55, heading), polar(p, s * 0.75, heading + 50), polar(p, s * 0.75, heading - 50)]
    c.polygon(nose, fill="ink", color="ink", width=0.5)


def star(c, p, r=0.22, fill=SHADE):
    """A star with five points, to stand for a point in the sky."""
    pts = [polar(p, r if k % 2 == 0 else r * 0.45, 90 + 36 * k) for k in range(10)]
    c.polygon(pts, fill=fill, color="ink", width=0.5)
