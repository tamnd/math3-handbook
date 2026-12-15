"""S4, Chapter 4, fig:s4-tens4-blocks. Ten times 36 with base ten blocks: (a) 36 is 3 rods and 6 small cubes;
(b) ten times as much is 3 flats and 6 rods, which is 360. Each small cube turns into a rod and each rod into a flat.

Method: 10 copies of a small cube make a rod and 10 copies of a rod make a flat, so the blocks of (b) have the same
counts as (a), one place up. The code checks that 3 tens and 6 ones is 36 and that 3 hundreds and 6 tens is 360.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_tens4 import blocks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

U = 0.1
assert 3 * 10 + 6 == 36 and 3 * 100 + 6 * 10 == 360 == 10 * 36


@figure("s4-tens4-blocks", size=(FULL, 1.7), panels=2, ratios=(1, 2.2), share=True, alt="On the left, 36 as 3 rods and 6 small cubes. On the right, ten times as much: 3 flats and 6 rods, which is 360.")
def blocks_fig(a, b):
    kid(a)
    blocks(a, 0, 0, 3, 6, u=U, gap=0.2)
    a.caption = "$36$"
    kid(b)
    blocks(b, 0, 3, 6, 0, u=U, gap=0.2, stack=1)
    b.caption = "$36 \\times 10 = 360$"
