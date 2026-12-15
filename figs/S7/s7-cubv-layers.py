"""S7, Chapter 10, fig:cubv-layers. Count a box by layers. (a) One layer of a box 4 cm long and 3 cm wide holds
4 x 3 = 12 cubes of 1 cm. (b) Two layers hold 2 x 12 = 24 cubes. (c) The box 4 cm by 3 cm by 2 cm, with a volume of
24 cubic centimetres.

Method: the layers are lists of unit cubes (s7_cubv.block); the box is s7_cubv.box. The asserts check the counts
and that the two layers fill the box: the same cubes as block(4, 3, 2).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import GREY, ACCENT, P, block, box, cubes, dims, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ONE = block(4, 3, 1)
TWO = ONE + block(4, 3, 1, 0, 0, 1)
assert len(ONE) == 12 and len(TWO) == 24 == 4 * 3 * 2
assert sorted(TWO) == sorted(block(4, 3, 2))


@figure("s7-cubv-layers", size=(FULL, 1.45), panels=3, share=True, alt="(a) One layer of cubes, 4 long and 3 wide: 12 cubes. (b) A second layer on top: 24 cubes. (c) The box 4 cm long, 3 cm wide and 2 cm high.")
def cubv_layers(a, b, c):
    for p in (a, b, c):
        kid(p)
    cubes(a, ONE)
    a.caption = "one layer: 12 cubes"
    cubes(b, TWO, paint=lambda q: GREY if q[2] == 0 else ACCENT)
    b.caption = "two layers: 24 cubes"
    box(c, 4, 3, 2)
    dims(c, 4, 3, 2, "4 cm", "3 cm", "2 cm")
    c.caption = "the box"
