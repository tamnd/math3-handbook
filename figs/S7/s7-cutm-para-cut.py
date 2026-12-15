"""S7, Chapter 7, fig:cutm-para-cut. Cut and move a parallelogram. (a) The parallelogram, base 6 cm and height
4 cm, with a cut along the height from D (dashed); the triangle on the left is shaded. (b) The triangle moves to the
right end, where it fits: the old place is dashed, and the shape is now a rectangle 6 cm by 4 cm, area 24 cm².

Method: parallelogram (0,0), (6,0), (8,4), (2,4); the piece (0,0), (2,0), (2,4) moves 6 to the right. The asserts
check that the moved piece and the rest make the rectangle (2,0) to (8,4) with no gap or overlap (areas add up).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, SHADE, area, dim, kid, moved, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

P = [(0, 0), (6, 0), (8, 4), (2, 4)]
PIECE = [(0, 0), (2, 0), (2, 4)]
REST = [(2, 0), (6, 0), (8, 4), (2, 4)]
NEW = [(x + 6, y) for x, y in PIECE]
R = rect(2, 0, 6, 4)
assert area(PIECE) + area(REST) == area(P) == 24
assert NEW == [(6, 0), (8, 0), (8, 4)]
assert area(REST) + area(NEW) == area(R) == 6 * 4


@figure("s7-cutm-para-cut", size=(FULL, 1.6), panels=2, share=True, alt="(a) A parallelogram with a base of 6 cm and a height of 4 cm. A dashed cut goes straight down from its top left corner, and the triangle on the left of the cut is shaded. (b) The shaded triangle has moved to the right end of the shape, along an arrow. Its old place is dashed. The shape is now a rectangle 6 cm long and 4 cm high.")
def cutm_para_cut(a, b):
    kid(a)
    kid(b)
    a.polygon(REST, fill=LIGHT, color=None)
    a.polygon(PIECE, fill=SHADE, color=None)
    a.polygon(P, fill=None, width=0.9)
    a.segment((2, 4), (2, 0), width=0.7, dash="dashed")
    a.right_angle((2, 0), (2, 4), (6, 0), s=5)
    dim(a, (0, 0), (6, 0), "6 cm", "below")
    dim(a, (2, 0), (2, 4), "4 cm", "right")
    a.caption = "cut along the height"
    b.polygon(REST, fill=LIGHT, width=0.9)
    moved(b, PIECE, NEW, via=[(1.2, -0.3), (4.2, -0.75), (7.2, -0.3)])
    dim(b, (2, 4), (8, 4), "6 cm", "above")
    dim(b, (8, 0), (8, 4), "4 cm", "right")
    b.caption = "move the piece"
