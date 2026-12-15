"""S5, Chapter 11, fig:fst-transfer. Ben gives 1/3 of his marbles to Kim, and then they have the same number; together
they have 36. (a) Before: Ben 3 units, Kim 1 unit. (b) After: Ben 2 units, Kim 2 units; the moved unit is hatched.

Method: 4 units are 36, so 1 unit is 9; the program checks 27 - 9 = 9 + 9.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

UNIT, H = 1.2, 0.7
U = 36 // 4
assert 3 * U - F(1, 3) * (3 * U) == U + F(1, 3) * (3 * U)


def names(c):
    c.label((-0.3, 1.3 + H / 2), r"\text{Ben}", pos="left", size="large")
    c.label((-0.3, H / 2), r"\text{Kim}", pos="left", size="large")


@figure("s5-story-transfer", size=(FULL, 2.4), panels=2, alt="Two pictures. Before: Ben has a bar of three equal units and Kim has a bar of one unit. After: Ben has two units, and Kim has two units, the second of them hatched because it came from Ben.")
def transfer(a, b):
    for k in (a, b):
        kid(k)
        k.caption = ""
        names(k)
    bar_model(a, [1] * 3, at=(0, 1.3), unit=UNIT, h=H, shade={0, 1, 2})
    bar_model(a, [1], at=(0, 0), unit=UNIT, h=H)
    bar_model(b, [1] * 2, at=(0, 1.3), unit=UNIT, h=H, shade={0, 1})
    bar_model(b, [1], at=(0, 0), unit=UNIT, h=H)
    rect(b, UNIT, 0, 2 * UNIT, H, fill=LIGHT)
    hatch(b, UNIT, 0, 2 * UNIT, H)
