"""S5, Chapter 11, fig:fst-practice-bars. Three bar models for exercises. (a) 4 units, 3 shaded, total 36, ? under the
shaded units. (b) 5 units, 2 shaded with 10 under them, ? over the bar. (c) Two bars, A of 2 units and B of 5 units,
with a brace 15 under the last 3 units of B.

Method: (a) 3/4 of 36 = 27; (b) 2/5 of 25 = 10; (c) 3 units are 15, so A = 10 and B = 25.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

assert F(3, 4) * 36 == 27 and F(2, 5) * 25 == 10 and 5 * (15 // 3) - 2 * (15 // 3) == 15


def tag(c, y, t):
    c.label((-1.3, y), r"\text{(" + t + ")}", pos="center", size="large")


@figure("s5-story-practice-bars", size=(FULL, 3.3), alt="Three bar models. (a) Four units, three shaded, with 36 over the bar and a question mark under the shaded units. (b) Five units, two shaded, with 10 under the shaded units and a question mark over the bar. (c) Two bars: A with two units and B with five units, and a brace under the last three units of B that says 15.")
def practice_bars(c):
    kid(c)
    bar_model(c, [1] * 4, at=(0, 6.0), unit=1.4, h=0.7, shade={0, 1, 2}, total="36", under=[(0, 3, "?")])
    tag(c, 6.35, "a")
    bar_model(c, [1] * 5, at=(0, 3.2), unit=1.1, h=0.7, shade={0, 1}, total="?", under=[(0, 2, "10")])
    tag(c, 3.55, "b")
    bar_model(c, [1] * 2, at=(0, 1.2), unit=1.1, h=0.7, shade={0, 1})
    bar_model(c, [1] * 5, at=(0, 0), unit=1.1, h=0.7, under=[(2, 5, "15")])
    tag(c, 0.95, "c")
    c.label((-0.3, 1.55), r"\text{A}", pos="left", size="large")
    c.label((-0.3, 0.35), r"\text{B}", pos="left", size="large")
