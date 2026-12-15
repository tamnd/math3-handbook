"""S4, Chapter 7, fig:s4-ord-opening. Ben's stickers: 5 loose stickers and 3 packs of 4 stickers, the story of the
expression 5 + 3 x 4.

Method: the loose stickers and the packs come from the numbers 5, 3 and 4; the code counts the counters it draws and
checks that the count is the value of 5 + 3 x 4 in the usual order (17), not the value from left to right (32).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ord import left_to_right, pack, value  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import counter, kid  # noqa: E402

LOOSE, PACKS, EACH = 5, 3, 4
TOKS = ["5", "+", "3", "x", "4"]
assert value(TOKS) == LOOSE + PACKS * EACH == 17
assert left_to_right(TOKS) == 32


@figure("s4-ord-opening", size=(FULL, 1.9), alt="Five loose stickers on the left, and three packs with four stickers in each pack on the right.")
def opening(c):
    kid(c)
    drawn = 0
    for i in range(LOOSE):
        counter(c, (0.3 + (i % 3) * 0.55, 0.85 - (i // 3) * 0.55), 0.2, "ring")
        drawn += 1
    c.brace((1.6, -0.1), (0.0, -0.1), "5")
    x = 2.6
    for p in range(PACKS):
        w, h = pack(c, x, -0.15, EACH, cols=2, step=0.55, r=0.2)
        drawn += EACH
        c.label((x + w / 2, h - 0.15), "4", pos="above", gap=4)
        x += w + 0.5
    assert drawn == value(TOKS)
