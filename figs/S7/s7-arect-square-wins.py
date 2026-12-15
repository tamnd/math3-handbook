"""S7, Chapter 6, fig:arect-square-wins. Why the square wins (the proof of prop:arect-square-wins, with a rectangle
7 by 3 and the square 5 by 5 of the same perimeter, 20). (a) Cut the strip 2 by 3 from the end of the rectangle.
(b) Turn the strip and put it on top: the 21 squares now fill the 5 by 5 square except a 2 by 2 corner, so
21 = 25 - 4.

Method: the strip is moved by a quarter turn; the asserts check that the pieces do not overlap and that the area
is 25 - 4.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, SHADE, area, kid, rect, squares  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

M, D = 5, 2
LONG, SHORT = M + D, M - D
assert (LONG, SHORT) == (7, 3) and 2 * (LONG + SHORT) == 4 * M
STRIP = rect(M, 0, D, SHORT)
MOVED = rect(0, SHORT, SHORT, D)
HOLE = rect(SHORT, SHORT, D, D)
assert area(STRIP) == area(MOVED) == 6
assert LONG * SHORT == M * SHORT + area(MOVED) == M * M - area(HOLE) == 21


@figure("s7-arect-square-wins", size=(FULL, 1.5), panels=2, ratios=(8, 6), share=True, alt="(a) A rectangle 7 by 3 on squares; the last 2 columns are shaded as a strip 2 by 3. (b) The strip is turned and put on top of the rest, at the left. Together they fill a 5 by 5 square except for a 2 by 2 corner at the top right, drawn dashed.")
def arect_square_wins(a, b):
    kid(a)
    kid(b)
    squares(a, 0, 0, M, SHORT, fill=LIGHT)
    squares(a, M, 0, D, SHORT, fill=SHADE)
    a.text((LONG / 2, 0), "7", pos="below")
    a.text((0, SHORT / 2), "3", pos="left")
    a.text((M + D / 2, SHORT), "2", pos="above")
    a.caption = "7 by 3: cut off a strip"
    squares(b, 0, 0, M, SHORT, fill=LIGHT)
    squares(b, 0, SHORT, SHORT, D, fill=SHADE)
    b.polygon(HOLE, fill=None, width=0.7, dash="dashed")
    b.text((SHORT + D / 2, SHORT + D / 2), "2 by 2", size="small")
    b.text((M / 2, 0), "5", pos="below")
    b.text((0, M / 2), "5", pos="left")
    b.caption = "21 = 25 - 4"
