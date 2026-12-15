"""S5, Chapter 11, fig:fst-compare. Ben has 3/5 as many marbles as Kim, and Kim has 12 more: Ben's bar has 3 units
and Kim's bar has 5 units of the same length, under it. A brace under Kim's last 2 units says 12.

Method: 2 units are 12, so 1 unit is 6; the program checks Ben 18 = 3/5 of Kim 30 and 30 - 18 = 12.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

UNIT = 1.2
U = 12 // 2
assert F(3, 5) * (5 * U) == 3 * U and 5 * U - 3 * U == 12


@figure("s5-story-compare", size=(WIDE, 2.4), alt="Two bars. The top bar, Ben, has three equal units. The bottom bar, Kim, has five units of the same length and starts at the same place. A brace under the last two units of Kim's bar says 12.")
def compare(c):
    kid(c)
    bar_model(c, [1] * 3, at=(0, 1.3), unit=UNIT, h=0.7, shade={0, 1, 2})
    bar_model(c, [1] * 5, at=(0, 0), unit=UNIT, h=0.7, under=[(3, 5, "12")])
    c.label((-0.3, 1.65), r"\text{Ben}", pos="left", size="large")
    c.label((-0.3, 0.35), r"\text{Kim}", pos="left", size="large")
