"""N13, Chapter 6, fig:hml-polygon. A hexagon is the common part of six half-planes.

The corners are the points with the angles 60k + 12 degrees on the circle of radius 1. The half-plane of the side k is
a.x < r with the outer normal a and r = cos 30.
"""

import math

from mhb.figlib import FULL, figure

B = 1.45
R = math.cos(math.pi / 6)
CORNER = [(math.cos(math.radians(60 * k + 12)), math.sin(math.radians(60 * k + 12))) for k in range(6)]
NORMAL = [(math.cos(math.radians(60 * k + 42)), math.sin(math.radians(60 * k + 42))) for k in range(6)]


def dot(a, x):
    return a[0] * x[0] + a[1] * x[1]


def clip(poly, a, r):
    """The part of a convex polygon with a.x < r."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        u, v = dot(a, p) - r, dot(a, q) - r
        if u <= 0:
            out.append(p)
        if u * v < 0:
            s = u / (u - v)
            out.append((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])))
    return out


BOX = [(-B, -B), (B, -B), (B, B), (-B, B)]
HALF = clip(BOX, NORMAL[0], R)
cut = BOX
for a in NORMAL:
    cut = clip(cut, a, R)
assert len(cut) == 6 and all(min(math.dist(p, q) for q in CORNER) < 1e-9 for p in cut)


def chord(a):
    """The part of the line a.x = R in the box."""
    pts = []
    for p, q in zip(BOX, BOX[1:] + BOX[:1]):
        u, v = dot(a, p) - R, dot(a, q) - R
        if u * v < 0:
            s = u / (u - v)
            pts.append((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])))
    assert len(pts) == 2
    return pts


ALT = ("Two squares. Left: a line cuts the square, and the part on one side is shaded. Right: six lines, and the hexagon "
       "between them is shaded.")


@figure("n13-hml-polygon", size=(FULL * 0.75, 2.1), panels=2, share=True, alt=ALT)
def polygon(h, x):
    h.region(HALF, color="accent", k=0.8)
    h.segment(*chord(NORMAL[0]), color="accent", width=1.2)
    x.region(CORNER, color="accent", k=0.6)
    for a in NORMAL:
        x.segment(*chord(a), color="accent", width=1.0)
    for c in (h, x):
        c.polygon(BOX, color="ink", width=0.6)
    h.caption = "one half-plane"
    x.caption = "the common part of six"
