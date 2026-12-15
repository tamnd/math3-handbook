"""S4, Chapter 1, fig:s4-mil-practice-blocks. Blocks for the exercises: (a) 1 big cube, 4 flats, 2 rods and
6 small cubes (1426); (b) 3 big cubes, 2 rods and 5 small cubes, no flats (3025); (c) 2 big cubes and 7 flats (2700).

Method: the counts are the digits of the answers; the code checks that each set of blocks adds up to its number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import blocks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

SETS = [(1, 4, 2, 6), (3, 0, 2, 5), (2, 7, 0, 0)]
ANSWERS = [1426, 3025, 2700]
for (t, h, te, o), n in zip(SETS, ANSWERS):
    assert 1000 * t + 100 * h + 10 * te + o == n
U = 0.1


@figure("s4-mil-practice-blocks", size=(FULL * 0.8, 3.0), panels=3, cols=1, share=True, alt="Three sets of base ten blocks. First: 1 big cube, 4 flats, 2 rods and 6 small cubes. Second: 3 big cubes, 2 rods and 5 small cubes. Third: 2 big cubes and 7 flats.")
def practice_blocks(a, b, c):
    for cv, (t, h, te, o), name in zip((a, b, c), SETS, ("first", "second", "third")):
        kid(cv)
        blocks(cv, t, h, te, o, u=U, gap=0.1, stack=1)
        cv.caption = name
