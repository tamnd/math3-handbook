"""S7, Chapter 5, fig:perim-same-area. Three rectangles made of the same 12 squares of 1 cm: 12 by 1, 6 by 2 and
4 by 3. The area is 12 square centimetres each time, but the perimeters are 26 cm, 16 cm and 14 cm.

Method: the rectangles are the (l, w) with l x w = 12 and l >= w; asserts check the areas and the perimeters.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, cells_of, fill_cells, kid, outline_cells  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

RECTS = [(12, 1), (6, 2), (4, 3)]
PLACE = [(0, 4.5), (0, 0), (8, 0)]
PERIMS = []


@figure("s7-perim-same-area", size=(FULL, 1.7), alt="Three rectangles, each made of 12 squares: 12 by 1 with a perimeter of 26 centimetres, 6 by 2 with a perimeter of 16 centimetres and 4 by 3 with a perimeter of 14 centimetres.")
def same_area(c):
    kid(c, "normalsize")
    for (l, w), (x, y) in zip(RECTS, PLACE):
        cells = cells_of(x, y, l, w)
        assert len(cells) == 12
        fill_cells(c, cells, fill=LIGHT)
        n = outline_cells(c, cells, width=1.6)
        assert n == 2 * (l + w)
        PERIMS.append(n)
        c.text((x + l / 2, y - 0.25), f"{l} by {w}: perimeter {n} cm", pos="below")
    assert PERIMS[-3:] == [26, 16, 14]
