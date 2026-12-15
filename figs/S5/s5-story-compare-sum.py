"""S5, Chapter 11, fig:fst-compare-sum. Lan's ribbon is 3/4 as long as Kim's, and together they are 140 cm: Lan's bar
has 3 units and Kim's bar has 4 units. A brace on the right of both bars says 140 cm.

Method: 7 units are 140, so 1 unit is 20; the program checks 60 = 3/4 of 80 and 60 + 80 = 140.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

UNIT = 1.3
U = 140 // 7
assert F(3, 4) * (4 * U) == 3 * U and 3 * U + 4 * U == 140


@figure("s5-story-compare-sum", size=(WIDE, 2.4), alt="Two bars. The top bar, Lan, has three equal units. The bottom bar, Kim, has four units of the same length. A brace on the right side of both bars says 140 centimetres.")
def compare_sum(c):
    kid(c)
    bar_model(c, [1] * 3, at=(0, 1.3), unit=UNIT, h=0.7, shade={0, 1, 2})
    bar_model(c, [1] * 4, at=(0, 0), unit=UNIT, h=0.7)
    x = 4 * UNIT + 0.25
    c.brace((x, 2.0), (x, 0.0), r"140\text{ cm}")
    c.label((-0.3, 1.65), r"\text{Lan}", pos="left", size="large")
    c.label((-0.3, 0.35), r"\text{Kim}", pos="left", size="large")
