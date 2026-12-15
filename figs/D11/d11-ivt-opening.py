"""D11, Chapter 2, fig:ivt-opening. The fifteen puzzle solved, and the position with the tiles 14 and 15 swapped.

The method: the program reads each board row by row, with the blank as 16, and counts the inversions. The solved
board has none, the right board has one, and the blank is in its home corner in both, so the invariant of Section 5
(the parity of the inversions plus the distance of the blank from the corner) is even on the left and odd on the
right.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import inversions, sliding_board  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

LEFT = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 0]]
RIGHT = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 15, 14, 0]]


def word(rows):
    return [t if t else 16 for row in rows for t in row]


assert inversions(word(LEFT)) == 0 and inversions(word(RIGHT)) == 1
assert sorted(word(RIGHT)) == list(range(1, 17))

ALT = ("Two four by four boards of the fifteen puzzle. On the left the tiles 1 to 15 stand in order with the blank in "
       "the bottom right corner. On the right the same, except that the tiles 15 and 14 in the bottom row are swapped "
       "and shaded.")


@figure("d11-ivt-opening", size=(FULL, 1.6), panels=2, alt=ALT)
def opening(left, right):
    sliding_board(left, 0, 0, LEFT, s=0.34)
    left.text((0.68, -0.22), "solved")
    sliding_board(right, 0, 0, RIGHT, s=0.34, mark=(14, 15))
    right.text((0.68, -0.22), "14 and 15 swapped")
