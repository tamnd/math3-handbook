"""S6, Chapter 10, fig:pcof-fifths-tenths. Two bars for 60 kg of potatoes. The top bar is cut into 5 equal parts of
12 kg, and 1 part is shaded: 20 % of 60 kg is 12 kg. The bottom bar is cut into 10 equal parts of 6 kg, and 1 part is
shaded: 10 % of 60 kg is 6 kg.

Method: bar_model() with 5 parts of 60 / 5 and 10 parts of 60 / 10; the asserts check 1/5 = 20 % and 1/10 = 10 %.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import bar_model, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WHOLE = 60
assert F(1, 5) == F(20, 100) and F(1, 10) == F(10, 100)
assert WHOLE % 5 == 0 and WHOLE % 10 == 0
U = 0.075


@figure("s6-pcof-fifths-tenths", size=(WIDE, 2.2), alt="Two bars of 60 kilograms. The top bar is cut into 5 parts of 12 kilograms with one part shaded. The bottom bar is cut into 10 parts of 6 kilograms with one part shaded.")
def fifths_tenths(c):
    kid(c)
    bar_model(c, [WHOLE // 5] * 5, labels=[str(WHOLE // 5)] * 5, at=(0.0, 1.35), unit=U, h=0.6, shade={0},
              total="60 \\text{ kg}", under=[(0, 1, "20\\,\\%")], size="normalsize")
    bar_model(c, [WHOLE // 10] * 10, labels=[str(WHOLE // 10)] * 10, at=(0.0, 0.0), unit=U, h=0.6, shade={0},
              under=[(0, 1, "10\\,\\%")], size="normalsize")
