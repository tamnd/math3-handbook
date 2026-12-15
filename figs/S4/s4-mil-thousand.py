"""S4, Chapter 1, fig:s4-mil-thousand. Ten hundreds make a thousand: (a) ten flats of 100 small cubes, side by side;
(b) the same ten flats put one behind the other: a big cube of 1000 small cubes.

Method: each flat is 10 x 10 x 1 small cubes and the big cube is 10 x 10 x 10; the code checks that 10 flats hold
1000 small cubes, the number of small cubes in the big cube.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import big_cube, flat, width  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

U = 0.09
FLAT = 10 * 10 * 1
BIG = 10 * 10 * 10
assert 10 * FLAT == BIG == 1000


@figure("s4-mil-thousand", size=(FULL, 1.7), panels=2, ratios=(2.2, 1), share=True, alt="Ten flats of a hundred small cubes in a row, and the same ten flats put together into one big cube of a thousand small cubes.")
def thousand(a, b):
    kid(a)
    kid(b)
    x = 0.0
    for k in range(10):
        w = flat(a, x, 0.0, U)
        x += w + 0.08
    a.text((x / 2, 1.35), "10 hundreds", pos="center", size="normalsize")
    a.caption = "ten flats"
    w = big_cube(b, 0.0, 0.0, U)
    b.text((w / 2, 1.35), "1000", pos="center", size="normalsize")
    b.caption = "a big cube"
