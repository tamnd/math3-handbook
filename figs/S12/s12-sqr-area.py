"""S12, Chapter 7, fig:sqr-area. The squares with the sides 1, 2, 3, 4 and 5, each cut into unit squares, with the
side under each square and the area over it.

Method: each square is drawn with a grid of unit cells, and the code counts the cells of a square of side n as
n rows of n cells and checks that the count is n^2 = 1, 4, 9, 16, 25.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import LIGHT, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

SIDES = [1, 2, 3, 4, 5]
GAP = 0.8
xs = [sum(SIDES[:i]) + GAP * i for i in range(len(SIDES))]
cells = [sum(1 for _ in range(n) for _ in range(n)) for n in SIDES]
assert cells == [n * n for n in SIDES] == [1, 4, 9, 16, 25]


@figure("s12-sqr-area", size=(WIDE, 1.9), alt="Five squares in a row with the sides 1, 2, 3, 4 and 5, cut into unit squares. Over them are the areas 1, 4, 9, 16 and 25.")
def area(c):
    for x, n, k in zip(xs, SIDES, cells):
        square(c, x, 0, n, fill=LIGHT, grid=1.0)
        c.label((x + n / 2, 0), str(n), pos="below")
        c.label((x + n / 2, n), f"{n}^2 = {k}", pos="above")
