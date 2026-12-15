"""S12, Chapter 10, fig:dist-mid-example. The points A(1, -2) and B(4, 2), with the midpoint M(2.5, 0) on the x-axis.
The distance AB is 5.

Method: the plane of the kit. The asserts check the midpoint and the distance, which S23 recalls.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import plane, dist2, mid  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B = (1, -2), (4, 2)
M = mid(A, B)
assert tuple(M) == (2.5, 0.0) and dist2(A, B) == 25


@figure("s12-dist-mid-example", size=(2.2, 2.2), alt="A coordinate plane from -1 to 5 across and -3 to 3 up. The segment from A at (1, -2) to B at (4, 2) crosses the x-axis at its midpoint M at (2.5, 0).")
def mid_example(c):
    P = plane(c, -1, 5, -3, 3, unit=0.5)
    c.segment(P(A), P(B), color="accent", width=1.4)
    c.point(P(A), "A(1, -2)", pos="right", color="accent", r=2.2)
    c.point(P(B), "B(4, 2)", pos="right", color="accent", r=2.2)
    c.point(P(M), "M(2.5, 0)", pos="above left", color="accent", r=2.2)
