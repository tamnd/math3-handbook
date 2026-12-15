"""S4, Chapter 7, fig:s4-ord-share-bar. The bar model of Kim's beads: the top bar has the parts 15 and 9; the bar
under it has the same length, cut into 4 equal parts, one for each friend, so each friend gets (15 + 9) / 4 = 6.

Method: both bars are drawn to scale from 15 + 9 = 24; the code checks that 4 parts of 6 fill the same length and
that 15 + 9 / 4 is not a whole number, so the brackets are needed.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ord import LIGHT, value  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import bar, kid  # noqa: E402

RED, BLUE, FRIENDS = 15, 9, 4
EACH = value(["(", "15", "+", "9", ")", "/", "4"])
assert EACH == 6 and EACH * FRIENDS == RED + BLUE
assert value(["15", "+", "9", "/", "4"]).denominator != 1
U = 0.2


@figure("s4-ord-share-bar", size=(WIDE, 1.7), alt="Two bars of the same length. The top bar has two parts, 15 and 9. The bar under it has four equal parts, each with a question mark.")
def share_bar(c):
    kid(c)
    bar(c, [RED, BLUE], ["15", "9"], at=(0, 0.95), unit=U, h=0.6, fills=[LIGHT, "white"])
    bar(c, [int(EACH)] * FRIENDS, ["?"] * FRIENDS, at=(0, 0), unit=U, h=0.6, fills=["white"] * FRIENDS)
