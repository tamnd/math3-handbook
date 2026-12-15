"""S7, Chapter 10, fig:cubv-composite. A solid made of two boxes, found in two ways. The solid is a box 5 cm long,
3 cm wide and 2 cm high, with a box 2 cm long, 3 cm wide and 2 cm high on top at the left end. (a) Cut across:
5 x 3 x 2 + 2 x 3 x 2 = 30 + 12 = 42 cubic centimetres. (b) Cut up and down: 2 x 3 x 4 + 3 x 3 x 2 = 24 + 18 = 42.

Method: the solid is a list of unit cubes; each picture paints the cubes of one part grey. The asserts check that
both cuts give two boxes that fill the solid with no cube twice, and that both sums are 42.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import ACCENT, GREY, P, block, cubes, dim, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SOLID = block(5, 3, 2) + block(2, 3, 2, 0, 0, 2)
assert len(SOLID) == len(set(SOLID)) == 42
CUT_A = (block(5, 3, 2), block(2, 3, 2, 0, 0, 2))
CUT_B = (block(2, 3, 4), block(3, 3, 2, 2, 0, 0))
for p, q in (CUT_A, CUT_B):
    assert not set(p) & set(q) and sorted(p + q) == sorted(SOLID)
assert [len(x) for x in CUT_A] == [30, 12] and [len(x) for x in CUT_B] == [24, 18]


def draw(c, grey):
    g = set(grey)
    cubes(c, SOLID, paint=lambda q: GREY if q in g else ACCENT)
    dim(c, P(0, 0, 0), P(5, 0, 0), "5 cm", "below")
    dim(c, P(0, 0, 0), P(0, 0, 4), "4 cm", "left")
    dim(c, P(5, 0, 0), P(5, 3, 0), "3 cm", "below right")
    dim(c, P(0, 3, 4), P(2, 3, 4), "2 cm", "above")
    dim(c, P(5, 3, 0), P(5, 3, 2), "2 cm", "right")


@figure("s7-cubv-composite", size=(FULL * 0.85, 1.75), panels=2, share=True, alt="A solid made of cubes: a box 5 cm long, 3 cm wide and 2 cm high, with a box 2 cm long on top at the left end, so the solid is 4 cm high at the left. (a) The top box is grey and the bottom box is coloured. (b) The left part, 2 cm long and 4 cm high, is grey and the right part, 3 cm long and 2 cm high, is coloured.")
def cubv_composite(a, b):
    kid(a)
    kid(b)
    draw(a, CUT_A[1])
    a.caption = "a cut across"
    draw(b, CUT_B[0])
    b.caption = "a cut up and down"
