"""S4, Chapter 1, fig:s4-mil-four-digit. Four-digit numbers in base ten blocks: (a) 2354 is 2 big cubes, 3 flats,
5 rods and 4 small cubes; (b) 3046 is 3 big cubes, no flats, 4 rods and 6 small cubes, so its hundreds digit is 0.

Method: the counts of the blocks come from the digits of each number, and the code checks that the blocks add up
to the number: 1000 for a big cube, 100 for a flat, 10 for a rod and 1 for a small cube.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import blocks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

U = 0.085
NUMS = [2354, 3046]


def digits(n):
    return [int(d) for d in str(n)]


for n in NUMS:
    t, h, te, o = digits(n)
    assert 1000 * t + 100 * h + 10 * te + o == n


@figure("s4-mil-four-digit", size=(FULL, 1.65), panels=2, ratios=(1, 1), share=True, alt="Base ten blocks for 2354: 2 big cubes, 3 flats, 5 rods and 4 small cubes. Base ten blocks for 3046: 3 big cubes, 4 rods and 6 small cubes, and no flats.")
def four_digit(a, b):
    for c, n in ((a, NUMS[0]), (b, NUMS[1])):
        kid(c)
        t, h, te, o = digits(n)
        blocks(c, t, h, te, o, u=U, gap=0.15, stack=1)
        c.caption = f"${n}$"
