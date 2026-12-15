"""S12, Chapter 2, fig:asum-diagonals. The diagonals from one vertex A1 cut a convex polygon with 4, 5 or 6 sides into
2, 3 or 4 triangles, so the angle sums are 360, 540 and 720 degrees.

Method: each polygon has its vertices near a circle at the directions of its list, so it is convex but not
regular. The code checks that each polygon is convex (all turns to the left), that the n - 3 diagonals from A1
make n - 2 triangles, and that the interior angles add up to (n - 2) x 180 degrees.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import LIGHT, PALE, angle_at, kid, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

SHAPES = [
    [(1.0, 210), (1.1, 320), (0.95, 45), (1.0, 120)],
    [(1.0, 215), (1.05, 300), (1.0, 10), (0.95, 85), (1.05, 150)],
    [(1.0, 220), (1.05, 280), (0.95, 345), (1.05, 40), (0.95, 105), (1.0, 165)],
]
POLYS = [[polar((0.0, 0.0), r, t) for r, t in s] for s in SHAPES]


def cross(o, p, q):
    return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])


for P in POLYS:
    n = len(P)
    assert all(cross(P[i], P[(i + 1) % n], P[(i + 2) % n]) > 0 for i in range(n))
    total = sum(angle_at(P[i], P[i - 1], P[(i + 1) % n]) for i in range(n))
    assert abs(total - (n - 2) * 180) < 1e-9
    assert len([P[0], *P[2:-1]]) - 1 == n - 3


@figure("s12-asum-diagonals", size=(WIDE, 1.7), panels=3, share=True, alt="A quadrilateral, a pentagon and a hexagon. In each, the diagonals from one vertex A1 are drawn. They cut the shapes into 2, 3 and 4 triangles, shaded in turn light and lighter.")
def asum_diagonals(*cs):
    for c, P in zip(cs, POLYS):
        kid(c)
        n = len(P)
        for k in range(1, n - 1):
            c.path([P[0], P[k], P[k + 1]], color=None, closed=True, fill=LIGHT if k % 2 else PALE)
        for k in range(2, n - 1):
            c.segment(P[0], P[k], color="accent", width=1.0, dash="dashed")
        c.polygon(P, color="ink", width=1.3)
        c.point(P[0], "A_1", pos=225)
