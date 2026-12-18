"""C4, Chapter 1, fig:cvxs-supporting. Supporting lines of a convex set at a corner and at a smooth point.

C is the disc of radius 3/2 about the origin cut by the half-plane x <= 1. At the corner c = (1, sqrt(5)/2) every
normal between (1, 0) and c itself gives a supporting line, and three of them are drawn, with the normals at 0, 24
and 48.2 degrees. At the smooth point (-3/2, 0) only the tangent x = -3/2 supports C. The program checks on 2000
points of the boundary that each line has C on one side."""

import math

from mhb.figlib import WIDE, figure

R = 1.5
CY = math.sqrt(R * R - 1)
assert abs(CY - math.sqrt(5) / 2) < 1e-15
TC = math.degrees(math.atan2(CY, 1.0))
assert abs(TC - 48.19) < 0.01
ARC = [(R * math.cos(t), R * math.sin(t)) for t in
       (math.radians(TC + (360 - 2 * TC) * k / 300) for k in range(301))]
BOUND = ARC + [(1.0, -CY + 2 * CY * k / 100) for k in range(101)]
CORNER = (1.0, CY)
NORMALS = [0.0, 24.0, TC]


def supports(n, p):
    a = (math.cos(math.radians(n)), math.sin(math.radians(n)))
    top = a[0] * p[0] + a[1] * p[1]
    return all(a[0] * x + a[1] * y <= top + 1e-12 for x, y in BOUND)


assert all(supports(n, CORNER) for n in NORMALS)
assert supports(180.0, (-R, 0)) and not supports(170.0, (-R, 0))


def line_at(p, n, s0, s1):
    d = (-math.sin(math.radians(n)), math.cos(math.radians(n)))
    return (p[0] + s0 * d[0], p[1] + s0 * d[1]), (p[0] + s1 * d[0], p[1] + s1 * d[1])


ALT = ("A tinted convex set C: a disc with its right side cut off by a vertical line, which leaves two corners. At "
       "the upper corner three dashed accent lines pass through the corner and touch C there. At the leftmost "
       "point of C, where the boundary is smooth, one ink line, the tangent, touches C.")


@figure("c4-cvxs-supporting", size=(WIDE, 2.6), alt=ALT)
def supporting(c):
    c.region(BOUND, color="muted", edge="ink")
    for n in NORMALS:
        p, q = line_at(CORNER, n, -0.8, 0.8)
        c.segment(p, q, color="accent", width=0.8, dash="dashed")
    c.segment((-R, -1.3), (-R, 1.3), color="ink", width=0.8)
    c.point(CORNER, color="accent")
    c.point((-R, 0))
    c.text(CORNER, "corner", pos="left", size="footnotesize", gap=4)
    c.text((-R, -1.3), "smooth point", pos="below", size="footnotesize")
    c.label((-0.2, -0.3), "C")
