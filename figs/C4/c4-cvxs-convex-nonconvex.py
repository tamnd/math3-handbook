"""C4, Chapter 1, fig:cvxs-convex-nonconvex. Two convex sets and two sets that are not convex, each with one segment
between two of its points.

(a) The ellipse (x/1.2)^2 + (y/0.8)^2 <= 1 and (b) a convex pentagon contain the whole segment. (c) The arch of the
points with 0.6 <= |p| <= 1.1 and angle between 20 and 160 degrees, and (d) the L shape [0, 2] x [0, 1] together
with [0, 1] x [0, 2], contain the two ends of the accent segment but not its midpoint. The program tests 201 points
of each segment, and checks that the pentagon is convex by the signs of its turns."""

import math

from _c4 import cross
from mhb.figlib import FULL, figure

N = 201


def on(p, q):
    return [(p[0] + (q[0] - p[0]) * k / (N - 1), p[1] + (q[1] - p[1]) * k / (N - 1)) for k in range(N)]


def in_ellipse(p):
    return (p[0] / 1.2) ** 2 + (p[1] / 0.8) ** 2 <= 1


PENT = [(-1.0, -0.7), (0.9, -0.8), (1.2, 0.3), (0.2, 0.9), (-0.9, 0.5)]
assert all(cross(PENT[i], PENT[(i + 1) % 5], PENT[(i + 2) % 5]) > 0 for i in range(5))   # a convex polygon


def in_pent(p):
    return all(cross(PENT[i], PENT[(i + 1) % 5], p) >= 0 for i in range(5))


def in_arch(p):
    r, t = math.hypot(*p), math.degrees(math.atan2(p[1], p[0]))
    return 0.6 <= r <= 1.1 and 20 <= t <= 160


def in_l(p):
    x, y = p
    return (0 <= x <= 2 and 0 <= y <= 1) or (0 <= x <= 1 and 0 <= y <= 2)


SEG = {"a": ((-0.9, 0.3), (0.7, -0.4)), "b": ((-0.7, -0.5), (0.6, 0.6)),
       "c": ((-0.8, 0.35), (0.8, 0.35)), "d": ((1.8, 0.7), (0.3, 1.8))}
assert all(in_ellipse(p) for p in on(*SEG["a"]))
assert all(in_pent(p) for p in on(*SEG["b"]))
for name, test in (("c", in_arch), ("d", in_l)):
    p, q = SEG[name]
    mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    assert test(p) and test(q) and not test(mid), name

T = [math.radians(20 + 140 * k / 60) for k in range(61)]
ARCH = [(1.1 * math.cos(t), 1.1 * math.sin(t)) for t in T] + [(0.6 * math.cos(t), 0.6 * math.sin(t)) for t in T[::-1]]
ELL = [(1.2 * math.cos(2 * math.pi * k / 120), 0.8 * math.sin(2 * math.pi * k / 120)) for k in range(120)]
L = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]

ALT = ("Four panels. (a) A tinted ellipse with a segment inside it. (b) A tinted convex pentagon with a segment "
       "inside it. (c) A tinted arch, part of a ring; an accent segment joins two points of the arch and passes "
       "through the hole under it. (d) A tinted L shape; an accent segment joins a point of the foot to a point of "
       "the upright and cuts the corner outside the L.")


def seg(c, p, q, color):
    c.segment(p, q, color=color, width=1.1)
    c.point(p, color=color)
    c.point(q, color=color)


@figure("c4-cvxs-convex-nonconvex", size=(FULL, 1.6), panels=4, share=False, alt=ALT)
def convex_nonconvex(a, b, c, d):
    a.region(ELL, color="muted", edge="ink")
    seg(a, *SEG["a"], "ink")
    a.caption = "convex"
    b.region(PENT, color="muted", edge="ink")
    seg(b, *SEG["b"], "ink")
    b.caption = "convex"
    c.region(ARCH, color="muted", edge="ink")
    seg(c, *SEG["c"], "accent")
    c.caption = "not convex"
    d.region(L, color="muted", edge="ink")
    seg(d, *SEG["d"], "accent")
    d.caption = "not convex"
