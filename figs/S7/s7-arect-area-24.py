"""S7, Chapter 6, fig:arect-area-24. All the rectangles with whole centimetre sides and an area of 24 cm²: 24 by 1,
12 by 2, 8 by 3 and 6 by 4. Their perimeters are 50, 28, 22 and 20 cm, used again in Section 5.

Method: the sides are the factor pairs of 24, found by a loop; the asserts check the pairs and the perimeters.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, area, dim, kid, perimeter, rect, squares  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PAIRS = [(24 // w, w) for w in range(1, 25) if 24 % w == 0 and 24 // w >= w]
assert PAIRS == [(24, 1), (12, 2), (8, 3), (6, 4)]
assert [perimeter(rect(0, 0, *p)) for p in PAIRS] == [50, 28, 22, 20]
PLACES = [(0, 5.5), (0, 0), (14.8, 0), (25.6, 0)]
assert all(area(rect(0, 0, *p)) == 24 for p in PAIRS)


@figure("s7-arect-area-24", size=(FULL, 1.9), alt="Four rectangles drawn on centimetre squares, each with an area of 24 square centimetres: a long strip 24 by 1, then 12 by 2, 8 by 3 and 6 by 4.")
def arect_area_24(c):
    kid(c)
    for (L, W), (x, y) in zip(PAIRS, PLACES):
        squares(c, x, y, L, W, fill=LIGHT)
        dim(c, (x, y), (x + L, y), f"{L} cm", "below")
        dim(c, (x, y), (x, y + W), f"{W} cm", "left")
