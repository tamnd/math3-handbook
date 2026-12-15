"""S7, Chapter 3, fig:shp-polygon-names. The names of Section 1: a triangle (3 sides), a quadrilateral (4), a
pentagon (5), a hexagon (6) and an octagon (8). The shapes are not regular, to show that the name counts the sides
and nothing else.

Method: each shape is a regular polygon with its corners moved in or out by a fixed small amount; asserts check that
the count of corners is the count of sides in the name.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

WOBBLE = [1.0, 0.82, 1.08, 0.9, 1.0, 0.86, 1.06, 0.92]
SHAPES = [("triangle", 3), ("quadrilateral", 4), ("pentagon", 5), ("hexagon", 6), ("octagon", 8)]
STEP = 2.5


def corners(k, n):
    centre = (STEP * k + 1.0, 0.95)
    return [polar(centre, 0.85 * WOBBLE[i], 90 + 360 * i / n + (8 if i % 2 else 0)) for i in range(n)]


for k, (_, n) in enumerate(SHAPES):
    assert len(corners(k, n)) == n


@figure("s7-shp-polygon-names", size=(FULL, 1.3), alt="Five shapes with their names under them: a triangle with 3 sides, a quadrilateral with 4, a pentagon with 5, a hexagon with 6 and an octagon with 8. The shapes are a little uneven.")
def shp_polygon_names(c):
    kid(c, "normalsize")
    for k, (name, n) in enumerate(SHAPES):
        pts = corners(k, n)
        c.polygon(pts, fill=LIGHT, color="ink", width=LINE)
        for p in pts:
            c.point(p, r=1.4)
        c.text((STEP * k + 1.0, -0.15), name, size="normalsize")
        c.text((STEP * k + 1.0, -0.55), f"{n} sides", size="normalsize")
