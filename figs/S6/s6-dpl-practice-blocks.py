"""S6, Chapter 2, fig:dpl-practice-blocks. Base ten blocks for an exercise, with the big cube as 1: 1 cube, 3 flats,
0 rods and 4 small cubes, which make 1.304.

Method: the count of each kind of block is a digit of 1.304; the program checks the sum 1 + 3/10 + 0/100 + 4/1000.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from _s6_dpl import block  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

COUNTS = [1, 3, 0, 4]  # cubes, flats, rods, small cubes
assert sum(F(n, 10 ** i) for i, n in enumerate(COUNTS)) == F(1304, 1000)
S = 2.0


@figure("s6-dpl-practice-blocks", size=(WIDE, 1.6), alt="Base ten blocks with the big cube as one: 1 big cube, 3 flats and 4 small cubes.")
def practice_blocks(c):
    kid(c)
    x = 0.0
    block(c, x, 0, S, S, S)
    x += S + 1.5
    for i in range(COUNTS[1]):
        block(c, x, i * S / 10 * 1.6, S, S / 10, S, grid=(10, 1, 10))
    x += S + 1.6
    for i in range(COUNTS[3]):
        block(c, x + i * 0.45, 0, S / 10, S / 10, S / 10, grid=(1, 1, 1))
