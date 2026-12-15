"""S7, Chapter 6, fig:arect-missing-lengths. A U shaped garden bed (lengths in metres). The bottom is 10, the left
side 6, the two top pieces 3 each and the notch 2 deep; the width of the notch and the right side are missing.
The notch is 10 - 3 - 3 = 4 wide, the right side is 6, and the area is 10 x 6 - 4 x 2 = 52 m².

Method: the corners are fixed by the lengths; the asserts check the missing lengths and the area by the shoelace.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, area, dim, kid, perimeter  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

U = [(0, 0), (10, 0), (10, 6), (7, 6), (7, 4), (3, 4), (3, 6), (0, 6)]
assert 10 - 3 - 3 == U[3][0] - U[6][0] == 4
assert area(U) == 10 * 6 - 4 * 2 == 52 == 2 * 3 * 6 + 4 * 4
assert perimeter(U) == 36


@figure("s7-arect-missing-lengths", size=(WIDE, 1.5), alt="A U shape: a rectangle 10 m long and 6 m high with a notch cut from the middle of the top. The two top pieces beside the notch are 3 m each, the notch is 2 m deep, and question marks stand at the width of the notch and at the right side.")
def arect_missing_lengths(c):
    kid(c)
    c.polygon(U, fill=LIGHT, width=0.9)
    dim(c, (0, 0), (10, 0), "10 m", "below")
    dim(c, (0, 0), (0, 6), "6 m", "left")
    dim(c, (0, 6), (3, 6), "3 m", "above")
    dim(c, (7, 6), (10, 6), "3 m", "above")
    dim(c, (3, 4), (3, 6), "2 m", "right")
    dim(c, (3, 4), (7, 4), "?", "below")
    dim(c, (10, 0), (10, 6), "?", "right")
