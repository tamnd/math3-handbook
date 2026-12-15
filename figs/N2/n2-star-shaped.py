"""N2, Chapter 12, fig:li-star-shaped.

(a) A star-shaped open set: the inside of the five-pointed star with outer radius 1.6 and inner radius 0.75, with
its centre c at the origin and the segments from c to some points. (b) The ring 0.6 < |x| < 1.6 is not star-shaped:
for each point c of it, the point -c (times a suitable factor) is in the ring, but the segment from c to it passes
the hole.

The method: the program checks that the segment from c to each drawn point of (a) stays in the star (by sampling and
a point-in-polygon test) and that the drawn segment of (b) meets the hole.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

STAR = [((1.6 if k % 2 == 0 else 0.75) * math.cos(math.pi / 2 + k * math.pi / 5),
         (1.6 if k % 2 == 0 else 0.75) * math.sin(math.pi / 2 + k * math.pi / 5)) for k in range(10)]


def inside(p, poly):
    x, y = p
    res = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            res = not res
    return res


TARGETS = [tuple(0.93 * np.array(STAR[k])) for k in range(0, 10, 2)] + [(0.45, -0.25), (-0.3, 0.1)]
for q in TARGETS:
    assert inside(q, STAR)
    assert all(inside(tuple(t * np.array(q)), STAR) for t in np.linspace(0.01, 1, 50))
C2, Q2 = np.array([1.1, 0.4]), np.array([-1.0, -0.6])
assert 0.6 < np.linalg.norm(C2) < 1.6 and 0.6 < np.linalg.norm(Q2) < 1.6
mid = min(np.linalg.norm(C2 + t * (Q2 - C2)) for t in np.linspace(0, 1, 201))
assert mid < 0.6
ALT = ("Two panels. (a) A shaded five-pointed star with a dot at its centre c and straight segments from c to the "
       "tips and to two other points, all inside the star. (b) A shaded ring around a white hole; a dashed segment "
       "joins two points of the ring and crosses the hole.")


@figure("n2-star-shaped", size=(FULL, 2.2), panels=2, alt=ALT)
def star(a, b):
    a.region(STAR, edge="accent")
    for q in TARGETS:
        a.segment((0, 0), q, color="ink", width=0.5)
        a.point(q, r=1.2)
    a.point((0, 0), r"\mathbf{c}", pos="below right")
    a.caption = r"star-shaped"
    t = np.linspace(0, 2 * math.pi, 181)
    outer = [(1.6 * math.cos(s), 1.6 * math.sin(s)) for s in t[:-1]]
    hole = [(0.6 * math.cos(s), 0.6 * math.sin(s)) for s in t[:-1]]
    b.region(outer, edge="accent")
    b.region(hole, color="white", k=0.0, edge="accent")
    b.segment(tuple(C2), tuple(Q2), color="ink", width=0.8, dash="dashed")
    b.point(tuple(C2), r"\mathbf{c}", pos="above right")
    b.point(tuple(Q2), r"\mathbf{x}", pos="below left")
    b.caption = r"not star-shaped"
