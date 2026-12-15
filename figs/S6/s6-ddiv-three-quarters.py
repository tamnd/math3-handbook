"""S6, Chapter 6, fig:ddiv-three-quarters. Three quarters on a hundred square: the square is cut into 4 equal blocks
of 5 x 5 cells, and 3 blocks are shaded, 75 cells, so 3/4 = 0.75.

Method: the shaded cells are the cells of three of the four 5 x 5 blocks; the program counts them and checks that the
count over 100 is 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import cells, kid, square  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

BLOCKS = [(range(0, 5), range(0, 5)), (range(0, 5), range(5, 10)), (range(5, 10), range(0, 5))]
SHADED = set().union(*(cells(r, k) for r, k in BLOCKS))
assert F(len(SHADED), 100) == F(3, 4)
W = 3.0


@figure("s6-ddiv-three-quarters", size=(HALF, 2.0), alt="A hundred square cut into four equal blocks of 25 cells. Three blocks, 75 cells, are shaded.")
def three_quarters(c):
    kid(c)
    square(c, 10, 10, shade=SHADED, w=W)
    c.segment((W / 2, 0), (W / 2, W), color="ink", width=1.4)
    c.segment((0, W / 2), (W, W / 2), color="ink", width=1.4)
