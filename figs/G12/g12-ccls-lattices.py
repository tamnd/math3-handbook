"""G12, Chapter 10, fig:ccls-lattices.

The cocharacter lattices of SU(2) x SU(2), SO(4) and SO(3) x SO(3) in the plane, with the four coroots.

The program finds each lattice again: it tests for each point (x, y) with coordinates in Z/4 if exp(2 pi i H) is in the
subgroup of the center by which we divide.
"""

import cmath
import math

import numpy as np

from _ccls import draw, points
from mhb.figlib import FULL, figure

BOX = (1.6, 1.6)
COROOTS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
Z2 = [(1, 0), (0, 1)]
DATA = [(Z2, {(1, 1)}, r"$SU(2) \times SU(2)$"), ([(0.5, 0.5), (0, 1)], {(1, 1), (-1, -1)}, "$SO(4)$"),
        ([(0.5, 0), (0, 0.5)], {(1, 1), (-1, -1), (1, -1), (-1, 1)}, r"$SO(3) \times SO(3)$")]
for basis, gamma, _ in DATA:
    found = []
    for x in np.arange(-6, 7) / 4:
        for y in np.arange(-6, 7) / 4:
            z = [cmath.exp(2j * math.pi * t) for t in (x, y)]
            if any(abs(z[0] - g[0]) + abs(z[1] - g[1]) < 1e-9 for g in gamma):
                found.append((x, y))
    assert sorted(found) == points(basis, BOX)
assert [len(points(b, (0.99, 0.99))) for b, _, _ in DATA] == [1, 5, 9]
ALT = ("Three sets of points with the same four arrows from the center. In the first all points are filled. The second "
       "has an open point in the middle of each square, the third also on each edge.")


@figure("g12-ccls-lattices", size=(FULL, 2.2), panels=3, alt=ALT)
def picture(x, y, z):
    for c, (basis, _, name) in zip((x, y, z), DATA):
        draw(c, basis, COROOTS, BOX, Z2)
        c.caption = name
