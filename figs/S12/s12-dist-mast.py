"""S12, Chapter 10, fig:dist-mast. A phone mast at M(2, -1) reaches 10 km. The village A(8, 7) is on the edge of
the circle, B(-5, 4) is inside and D(10, -8) is outside.

Method: the plane of the kit with numbers at every fourth line. The asserts check the three squares of the
distances: 100, 74 and 113, compared with 10^2 = 100.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import plane, dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

M, R = (2, -1), 10
V = [((8, 7), "A", "above right"), ((-5, 4), "B", "right"), ((10, -8), "D", "right")]
assert [dist2(M, p) for p, _, _ in V] == [100, 74, 113]


@figure("s12-dist-mast", size=(2.9, 2.9), alt="A coordinate plane from -9 to 13 across and -12 to 10 up. A circle with the centre M at (2, -1) and the radius 10 is the range of a phone mast. Village A at (8, 7) is on the circle, village B at (-5, 4) is inside it, and village D at (10, -8) is outside it.")
def mast(c):
    U = 0.13
    P = plane(c, -9, 13, -12, 10, unit=U, every=4, grid=False, skip=("x-8", "x12"))
    c.circle(P(M), R * U, color="accent", width=1.2, fill=None)
    c.point(P(M), "M", pos="below", r=2.0)
    for p, name, pos in V:
        c.point(P(p), name, pos=pos, color="accent", r=2.2)
