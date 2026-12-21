"""N7, Chapter 7, fig:wtop-extreme. Extreme points of three convex sets in the plane.

The sets are a convex pentagon, the closed unit disc, and the closed upper half disc. The extreme points are the five
vertices, the whole circle, and the upper half circle with its two ends (+-1, 0). The program checks that each vertex
of the pentagon is not a convex combination of the other four, and that the midpoint of two points of the diameter of
the half disc lies on the diameter, so the inner points of the diameter are not extreme.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PENT = [(math.cos(math.radians(90 + 72 * k)), math.sin(math.radians(90 + 72 * k))) for k in range(5)]
PENT = [(1.05 * x + 0.08 * y, 0.95 * y) for x, y in PENT]


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


for k in range(5):
    a, b, c = PENT[k - 1], PENT[k], PENT[(k + 1) % 5]
    assert cross(a, b, c) > 0.1          # strictly convex at each vertex
for x in np.linspace(-0.9, 0.9, 7):
    assert abs(((x - 0.1) + (x + 0.1)) / 2 - x) < 1e-15

ALT = ("Three panels. Left: a shaded convex pentagon with its five vertices drawn as thick dots. Middle: a shaded "
       "closed disc whose boundary circle is drawn thick. Right: a shaded closed half disc whose upper half circle is "
       "drawn thick, with thick dots at its two ends; the diameter is drawn thin.")


@figure("n7-wtop-extreme", size=(FULL, 1.75), panels=3, share=True, aspect="equal", alt=ALT)
def extreme(a, b, c):
    for cv in (a, b, c):
        cv.view(-1.25, 1.25, -1.15, 1.2)
    a.region(PENT, color="accent", k=0.8, edge="muted")
    for p in PENT:
        a.point(p, r=2.2, color="accent")
    a.caption = "a polygon"
    disc = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)[:-1]]
    b.region(disc, color="accent", k=0.8)
    b.circle((0, 0), 1, color="accent", width=2.0)
    b.caption = "a closed disc"
    half = [(math.cos(t), math.sin(t)) for t in np.linspace(0, math.pi, 73)]
    c.region(half, color="accent", k=0.8)
    c.segment((-1, 0), (1, 0), color="muted", width=0.5)
    c.arc((0, 0), 1, 0, 180, color="accent", width=2.0)
    c.point((-1, 0), r=2.2, color="accent")
    c.point((1, 0), r=2.2, color="accent")
    c.caption = "a closed half disc"
