"""S12, Chapter 10, fig:dist-circle-example. The circle (x - 2)^2 + (y + 1)^2 = 9 with the centre (2, -1) and the
radius 3, and its four points straight above, below, left and right of the centre.

Method: the plane of the kit. The asserts check that the four points satisfy the equation.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import plane  # noqa: E402

from mhb.figlib import figure  # noqa: E402

CX, CY, R = 2, -1, 3
PTS = [((2, 2), "above right"), ((5, -1), "right"), ((2, -4), "below right"), ((-1, -1), "below left")]
for (x, y), _ in PTS:
    assert (x - CX) ** 2 + (y - CY) ** 2 == R * R


@figure("s12-dist-circle-example", size=(2.4, 2.6), alt="A coordinate plane from -2 to 6 across and -5 to 3 up. A circle has its centre at (2, -1) and the radius 3. The points (2, 2), (5, -1), (2, -4) and (-1, -1) on the circle are marked.")
def circle_example(c):
    U = 0.4
    P = plane(c, -2, 6, -5, 3, unit=U, skip=("x-1", "x5", "y1", "y-3"))
    c.circle(P((CX, CY)), R * U, color="accent", width=1.3)
    c.point(P((CX, CY)), "(2, -1)", pos="below right", r=2.0, size="footnotesize")
    for (x, y), pos in PTS:
        c.point(P((x, y)), f"({x}, {y})", pos=pos, color="accent", r=2.2, size="footnotesize")
