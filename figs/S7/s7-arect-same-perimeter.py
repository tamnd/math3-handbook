"""S7, Chapter 6, fig:arect-same-perimeter. Five rectangles with whole centimetre sides and the same perimeter,
20 cm: 9 by 1, 8 by 2, 7 by 3, 6 by 4 and 5 by 5. Their areas are 9, 16, 21, 24 and 25 cm²; the square has the
biggest area.

Method: the sides are the pairs with length + width = 10; the asserts check the perimeters and the areas.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, area, kid, perimeter, rect, squares  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PAIRS = [(L, 10 - L) for L in range(9, 4, -1)]
assert all(perimeter(rect(0, 0, *p)) == 20 for p in PAIRS)
assert [area(rect(0, 0, *p)) for p in PAIRS] == [9, 16, 21, 24, 25]
GAP = 1.8


@figure("s7-arect-same-perimeter", size=(FULL, 1.45), alt="Five rectangles on centimetre squares, side by side: 9 by 1, 8 by 2, 7 by 3, 6 by 4 and 5 by 5. Over each are its sides, and under each is its area: 9, 16, 21, 24 and 25 square centimetres.")
def arect_same_perimeter(c):
    kid(c)
    x = 0.0
    for L, W in PAIRS:
        squares(c, x, 0, L, W, fill=LIGHT)
        c.text((x + L / 2, W), f"{L} by {W}", pos="above")
        c.text((x + L / 2, 0), f"{L * W} cm²", pos="below")
        x += L + GAP
