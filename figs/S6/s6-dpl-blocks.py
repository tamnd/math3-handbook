"""S6, Chapter 2, fig:dpl-blocks. Base ten blocks with the big cube as the whole: the cube is 1, a flat is 0.1, a rod
is 0.01 and a small cube is 0.001. Under each block are its decimal and its name.

Method: the blocks are boxes of 10 x 10 x 10, 10 x 1 x 10, 10 x 1 x 1 and 1 x 1 x 1 small cubes, drawn with block();
the label of each block is its count of small cubes divided by 1000, written with dec().
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from _s6_dpl import block  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

S = 2.2  # side of the big cube
BLOCKS = [((10, 10, 10), "one"), ((10, 1, 10), "one tenth"), ((10, 1, 1), "one hundredth"),
          ((1, 1, 1), "one thousandth")]
VALUES = [F(a * b * d, 1000) for (a, b, d), _ in BLOCKS]
assert VALUES == [1, F(1, 10), F(1, 100), F(1, 1000)]


@figure("s6-dpl-blocks", size=(WIDE, 2.0), alt="Four base ten blocks: a big cube labelled 1, a flat labelled 0.1, a rod labelled 0.01 and a small cube labelled 0.001.")
def blocks(c):
    kid(c)
    slot = 3.4
    for i, (((nx, ny, nz), name), v) in enumerate(zip(BLOCKS, VALUES)):
        w, h, d = S * nx / 10, S * ny / 10, S * nz / 10
        full = w + d * 0.45 * 0.7071
        cx = i * slot + slot / 2
        block(c, cx - full / 2, 0, w, h, d, grid=(nx, ny, nz))
        c.label((cx, -0.15), dec(v), pos="below")
        c.text((cx, -0.75), name, pos="below", size="normalsize")
