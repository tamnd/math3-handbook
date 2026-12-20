"""S7, Chapter 5, fig:perim-same-twenty. The five rectangles with whole sides and a perimeter of 20 cm, on square
paper: 9 by 1, 8 by 2, 7 by 3, 6 by 4 and 5 by 5. In each, the length and the width add up to 10, half of 20.
The numbers in the squares are the areas: 9, 16, 21, 24 and 25 square centimetres.

Method: the rectangles are all (l, w) with l + w = 10 and l >= w >= 1; asserts check the perimeters and the
areas. They are placed in two columns that do not overlap (checked).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, grid, kid, perimeter, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

RECTS = [(l, 10 - l) for l in range(9, 4, -1)]
assert RECTS == [(9, 1), (8, 2), (7, 3), (6, 4), (5, 5)]
assert all(perimeter([(0, 0), (l, 0), (l, w), (0, w)]) == 20 for l, w in RECTS)
AREAS = [l * w for l, w in RECTS]
assert AREAS == [9, 16, 21, 24, 25]
# lower left corners: the first three in a left column (from the top), the last two in a right column
PLACE = {(9, 1): (0, 9), (8, 2): (0, 5.5), (7, 3): (0, 0.5), (6, 4): (13, 6), (5, 5): (13, 0)}
boxes = [(x, y, x + l, y + w) for (l, w), (x, y) in PLACE.items()]
for i, a in enumerate(boxes):
    for b in boxes[i + 1:]:
        assert a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1]


@figure("s7-perim-same-twenty", size=(WIDE, 2.9), alt="Five rectangles on square paper, each with a perimeter of 20 centimetres: 9 by 1, 8 by 2, 7 by 3, 6 by 4 and 5 by 5. Their areas are 9, 16, 21, 24 and 25 squares.")
def same_twenty(c):
    kid(c, "small")
    for (l, w), (x, y) in PLACE.items():
        rect(c, x, y, x + l, y + w, fill=LIGHT, width=0.2)
        grid(c, x, y, l, w, color="muted", width=0.3)
        rect(c, x, y, x + l, y + w, fill=None, width=1.2)
        c.label((x + l, y + w / 2), f"{l} \\text{{ by }} {w}", pos="right", gap=3)
        # the number goes in the middle of a square, not on a grid line
        cx = x + l // 2 + 0.5 if l % 2 == 0 else x + l / 2
        cy = y + w // 2 + 0.5 if w % 2 == 0 else y + w / 2
        c.text((cx, cy), f"{l * w}", size="small", color="accent")
