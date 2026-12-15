"""S7, Chapter 10, fig:cubv-take-away. Take away a piece. (a) A solid: a box 6 cm long, 4 cm wide and 3 cm high
with a step cut from the top at the right end, 2 cm long, 4 cm wide and 1 cm high. (b) The whole box is
6 x 4 x 3 = 72 cubic centimetres and the piece is 2 x 4 x 1 = 8, so the solid is 72 - 8 = 64 cubic centimetres.

Method: the box and the piece are lists of unit cubes; the solid is the box with the piece taken out. In (b) the
cubes of the piece are grey. The asserts check the counts.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import ACCENT, GREY, P, block, cubes, dim, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

BOX = block(6, 4, 3)
PIECE = block(2, 4, 1, 4, 0, 2)
SOLID = [q for q in BOX if q not in set(PIECE)]
assert len(BOX) == 72 and len(PIECE) == 8 and set(PIECE) <= set(BOX)
assert len(SOLID) == 72 - 8 == 64


@figure("s7-cubv-take-away", size=(FULL * 0.85, 1.6), panels=2, share=True, alt="(a) A solid made of cubes: a box 6 cm long, 4 cm wide and 3 cm high with a step 2 cm long and 1 cm high cut away at the top right. (b) The whole box, with the cubes of the step shown in grey.")
def cubv_take_away(a, b):
    kid(a)
    kid(b)
    cubes(a, SOLID)
    dim(a, P(0, 0, 0), P(6, 0, 0), "6 cm", "below")
    dim(a, P(0, 0, 0), P(0, 0, 3), "3 cm", "left")
    dim(a, P(6, 0, 0), P(6, 4, 0), "4 cm", "below right")
    a.caption = "the solid"
    p = set(PIECE)
    cubes(b, BOX, paint=lambda q: GREY if q in p else ACCENT)
    b.caption = "the box and the piece"
