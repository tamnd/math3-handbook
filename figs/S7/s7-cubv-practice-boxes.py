"""S7, Chapter 10, fig:cubv-practice-boxes. Boxes for the exercises. (a) A box 8 cm long, 5 cm wide and 2 cm high:
80 cubic centimetres. (b) A box 6 cm long and 5 cm wide with
a volume of 90 cubic centimetres: its height is 3 cm. (c) A solid of two boxes: 6 by 4 by 2 at the bottom and
3 by 4 by 3 on top at the left: 48 + 36 = 84 cubic centimetres.

Method: s7_cubv.box at the true sizes; (c) is two boxes, the top one drawn after the bottom one (it is in front of
the parts of the bottom box that it covers). The asserts check the volumes and the missing height.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import ACCENT, P, box, dim, dims, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert 8 * 5 * 2 == 80
assert 90 // (6 * 5) == 3 and 3 * 6 * 5 == 90
assert 6 * 4 * 2 + 3 * 4 * 3 == 48 + 36 == 84


@figure("s7-cubv-practice-boxes", size=(FULL, 1.7), panels=3, ratios=(10.5, 8.5, 8.5), share=True, alt="(a) A box 8 cm long, 5 cm wide and 2 cm high. (b) A box 6 cm long and 5 cm wide, with a volume of 90 cubic centimetres and a height marked with a question mark. (c) A solid made of a box 6 cm long, 4 cm wide and 2 cm high, with a box 3 cm long and 3 cm high on top at the left end.")
def cubv_practice_boxes(a, c, d):
    for p in (a, c, d):
        kid(p)
    box(a, 8, 5, 2)
    dims(a, 8, 5, 2, "8 cm", "5 cm", "2 cm")
    box(c, 6, 5, 3)
    dims(c, 6, 5, 3, "6 cm", "5 cm", "?")
    c.text(P(3, 0, 1.5), "90 cm$^3$", size="normalsize")
    box(d, 6, 4, 2, colors=ACCENT)
    box(d, 3, 4, 3, at=(0, 0, 2))
    dim(d, P(0, 0, 0), P(6, 0, 0), "6 cm", "below")
    dim(d, P(6, 0, 0), P(6, 4, 0), "4 cm", "below right")
    dim(d, P(0, 0, 0), P(0, 0, 5), "5 cm", "left")
    dim(d, P(0, 4, 5), P(3, 4, 5), "3 cm", "above")
    dim(d, P(6, 4, 0), P(6, 4, 2), "2 cm", "right")
