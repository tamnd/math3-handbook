"""S5, Chapter 11, fig:fst-equal-parts. 2/3 of Kim's beads is 3/4 of Ben's beads, and they have 85 beads in all:
2/3 = 6/9 and 3/4 = 6/8, so Kim's bar has 9 units and Ben's bar has 8 units, with 6 shaded in each. A brace on the
right of both bars says 85.

Method: 17 units are 85, so 1 unit is 5; the program checks 2/3 of 45 = 3/4 of 40 = 30 and 45 + 40 = 85.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

UNIT = 0.7
U = 85 // 17
assert F(2, 3) * (9 * U) == F(3, 4) * (8 * U) == 30 and 9 * U + 8 * U == 85


@figure("s5-story-equal-parts", size=(FULL, 2.4), alt="Two bars of equal units. The top bar, Kim, has nine units with the first six shaded. The bottom bar, Ben, has eight units with the first six shaded. A brace on the right of both bars says 85.")
def equal_parts(c):
    kid(c)
    bar_model(c, [1] * 9, at=(0, 1.3), unit=UNIT, h=0.7, shade=set(range(6)))
    bar_model(c, [1] * 8, at=(0, 0), unit=UNIT, h=0.7, shade=set(range(6)))
    x = 9 * UNIT + 0.25
    c.brace((x, 2.0), (x, 0.0), "85")
    c.label((-0.3, 1.65), r"\text{Kim}", pos="left", size="large")
    c.label((-0.3, 0.35), r"\text{Ben}", pos="left", size="large")
