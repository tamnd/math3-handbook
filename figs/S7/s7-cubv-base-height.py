"""S7, Chapter 10, fig:cubv-base-height. Volume is the area of the base times the height. (a) The base of a box,
5 cm by 4 cm, has an area of 20 square centimetres, so one layer holds 20 cubes. (b) The box is 3 cm high, so it
holds 3 layers: 3 x 20 = 60 cubic centimetres.

Method: the base is the page image of the rectangle 5 by 4 in the floor, with its 20 unit squares; the box is
s7_cubv.box(5, 4, 3) with the unit squares on its faces. The asserts check 5 x 4 = 20 and 20 x 3 = 60.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import FRONT, P, THIN, box, dim, dims, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W, H = 5, 4, 3
BASE = [P(0, 0, 0), P(L, 0, 0), P(L, W, 0), P(0, W, 0)]
assert L * W == 20 and L * W * H == 60


@figure("s7-cubv-base-height", size=(FULL * 0.85, 1.5), panels=2, share=True, alt="(a) The base of a box, a rectangle 5 cm by 4 cm, split into 20 squares. (b) The box 5 cm long, 4 cm wide and 3 cm high, with the squares on its faces.")
def cubv_base_height(a, b):
    kid(a)
    kid(b)
    a.polygon(BASE, fill=FRONT, width=0.8)
    for i in range(1, L):
        a.segment(P(i, 0, 0), P(i, W, 0), width=THIN)
    for j in range(1, W):
        a.segment(P(0, j, 0), P(L, j, 0), width=THIN)
    dim(a, P(0, 0, 0), P(L, 0, 0), "5 cm", "below")
    dim(a, P(L, 0, 0), P(L, W, 0), "4 cm", "below right")
    a.caption = "the base: 20 cm$^2$"
    box(b, L, W, H, grid=True)
    dims(b, L, W, H, "5 cm", "4 cm", "3 cm")
    b.caption = "3 layers: 60 cm$^3$"
