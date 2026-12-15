"""S4, front matter, fig:s4-ready-pictures. The pictures of the test "Are you ready?": (a) base ten blocks for 206,
two flats and six small cubes and no rods (question 1); (b) an array of 4 rows of 6 dots (question 8).

Method: the blocks come from the digits of 206, so the count of each kind of block is the digit of its place; the
array is drawn row by row from the two numbers, and the code counts the dots.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_front import cube, flat  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import array, kid  # noqa: E402

N = 206
H, T, O = (int(d) for d in str(N))
assert (H, T, O) == (2, 0, 6)
ROWS, COLS = 4, 6
assert ROWS * COLS == 24
U = 0.14


@figure("s4-ready-pictures", size=(WIDE, 2.0), panels=2, ratios=(1.2, 1), share=False, alt="Two pictures for the test: base ten blocks with two flats and six small cubes, and an array of dots in 4 rows of 6.")
def ready_pictures(a, b):
    kid(a)
    kid(b)
    x = 0.0
    for _ in range(H):
        x += flat(a, x, 0.0, U) + 0.3
    x += 0.2
    for i in range(O):
        cube(a, x + (i % 2) * 0.32, (i // 2) * 0.32, U)
    a.caption = "blocks"
    array(b, ROWS, COLS)
    b.caption = "array"
