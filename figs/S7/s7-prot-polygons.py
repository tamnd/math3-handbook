"""S7, Chapter 2, fig:prot-polygons. (a) A diagonal cuts a four sided shape into two triangles, so its angles make
2 x 180 = 360 degrees. (b) Two diagonals from one corner cut a five sided shape into three triangles, so its angles
make 3 x 180 = 540 degrees.

Method: the corners are fixed points of a convex shape; the triangles are shaded in turn, and asserts check that
each shape is convex (each turn along the outline is to the left), so the diagonals stay inside.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import LIGHT, SHADE, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

Q = [(0.0, 0.0), (3.4, 0.3), (3.0, 2.3), (0.6, 1.8)]
P = [(6.0, 0.0), (9.0, 0.0), (9.8, 1.6), (7.6, 2.7), (5.6, 1.7)]


def convex(pts):
    n = len(pts)
    for k in range(n):
        (x0, y0), (x1, y1), (x2, y2) = pts[k], pts[(k + 1) % n], pts[(k + 2) % n]
        if (x1 - x0) * (y2 - y1) - (y1 - y0) * (x2 - x1) <= 0:
            return False
    return True


assert convex(Q) and convex(P)
assert (len(Q) - 2) * 180 == 360 and (len(P) - 2) * 180 == 540


@figure("s7-prot-polygons", size=(FULL, 1.8), alt="A four sided shape cut by one diagonal into two triangles, and a five sided shape cut by two diagonals from one corner into three triangles.")
def prot_polygons(c):
    kid(c)
    for shape in (Q, P):
        for k in range(1, len(shape) - 1):
            c.polygon([shape[0], shape[k], shape[k + 1]], fill=SHADE if k % 2 else LIGHT, width=0.6)
        c.polygon(shape, width=1.0)
    c.text((1.7, -0.5), "(a) 2 × 180° = 360°", size="normalsize")
    c.text((7.7, -0.5), "(b) 3 × 180° = 540°", size="normalsize")
