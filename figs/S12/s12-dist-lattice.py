"""S12, Chapter 10, fig:dist-lattice. The circle x^2 + y^2 = 25 and its 12 points with whole coordinates.

Method: the plane of the kit; the 12 points are found by a search over the grid, and the asserts check the count.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import plane  # noqa: E402

from mhb.figlib import figure  # noqa: E402

PTS = [(x, y) for x in range(-5, 6) for y in range(-5, 6) if x * x + y * y == 25]
assert len(PTS) == 12 and (3, 4) in PTS and (-4, -3) in PTS


@figure("s12-dist-lattice", size=(2.4, 2.4), alt="A coordinate plane from -6 to 6 in both directions. The circle with the centre at the origin and the radius 5 goes through 12 grid points: (5, 0), (4, 3), (3, 4), (0, 5) and the points that the signs give in the other quadrants.")
def lattice(c):
    U = 0.3
    P = plane(c, -6, 6, -6, 6, unit=U, every=2)
    c.circle(P((0, 0)), 5 * U, color="accent", width=1.3)
    for p in PTS:
        c.point(P(p), color="accent", r=2.0)
    c.label(P((3, 4)), "(3, 4)", pos="above right", size="footnotesize")
