"""S7, Chapter 11, fig:nets-dice. Two nets of a die with some numbers on them. (a) A cross: a column of four
squares with the 1 at the top and the 3 at the bottom, and the 2 on the left arm. (b) A row of four squares with one
square above the second and one below the third; the 1 and the 4 are the first two squares of the row and the 2 is
above the second.

Method: rolls() of s7_nets folds each net. The asserts fill in the empty squares as ex:nets-dice does (the square
opposite n gets 7 - n) and check that the result is a die: six different numbers, and every pair of opposite faces
adds up to 7. They also check the steps of the example: in (a) the pairs are found by rows of three, and in (b) two
pairs come from rows of three and the last two squares are opposite.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, folds, kid, opposite, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A = {(1, 3): 1, (0, 2): 2, (1, 0): 3, (1, 2): None, (2, 2): None, (1, 1): None}
B = {(0, 1): 1, (1, 1): 4, (1, 2): 2, (2, 1): None, (3, 1): None, (2, 0): None}


def finish(net):
    cells = list(net)
    assert folds(cells)
    full = dict(net)
    for p, n in net.items():
        if n is None:
            continue
        q = [r for r in cells if opposite(cells, p, r)]
        assert len(q) == 1 and net[q[0]] is None
        full[q[0]] = 7 - n
    assert sorted(full.values()) == [1, 2, 3, 4, 5, 6]
    return full


FA, FB = finish(A), finish(B)
assert (FA[(1, 1)], FA[(2, 2)], FA[(1, 2)]) == (6, 5, 4)
assert (FB[(2, 1)], FB[(3, 1)], FB[(2, 0)]) == (6, 3, 5)
assert opposite(list(B), (1, 2), (2, 0))


@figure("s7-nets-dice", size=(WIDE, 1.6), panels=2, ratios=(3.4, 4.4), share=True, alt="(a) A cross of six squares. The top square has 1, the left arm has 2 and the bottom square has 3. (b) A row of four squares with one square above the second and one below the third. The first square of the row has 1, the second has 4 and the square above it has 2.")
def nets_dice(a, b):
    for c, net in ((a, A), (b, B)):
        kid(c)
        for (x, y), n in net.items():
            square(c, x, y, fill=LIGHT if n else "white", text=str(n) if n else None, size="large")
    a.caption = "a cross"
    b.caption = "a row of four"
