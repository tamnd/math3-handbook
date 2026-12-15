"""S4, Chapter 7, fig:s4-ord-change-bar. The bar model of Lan's change: a bar of 50 with three parts of 8 for the
notebooks and the change as the part that is not known, so the change is 50 - 3 x 8 = 26.

Method: the bar is cut into parts of the sizes 8, 8, 8 and the rest, drawn to scale; the code checks that the parts
add to 50 and that the rest is the value of 50 - 3 x 8.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ord import LIGHT, value  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import bar, kid  # noqa: E402

WHOLE, K, PRICE = 50, 3, 8
REST = value(["50", "-", "3", "x", "8"])
PARTS = [PRICE] * K + [int(REST)]
assert sum(PARTS) == WHOLE and REST == 26


@figure("s4-ord-change-bar", size=(WIDE, 1.2), alt="A bar with the whole 50 over it. Three short parts on the left each have 8 in them. The long part on the right has a question mark.")
def change_bar(c):
    kid(c)
    bar(c, PARTS, ["8"] * K + ["?"], unit=0.1, h=0.6, fills=[LIGHT] * K + ["white"], total="50")
