"""S5, Chapter 5, fig:same-not-fourteenths. Two strips of the same length: (top) 7 equal parts with 5 shaded, the
5/7 of the fence; (bottom) 14 equal parts with 5 shaded, the wrong answer 5/14. A dashed line marks the half.

Method: 5/7 is more than 1/2 and 5/14 is less than 1/2; the program checks 5/14 < 1/2 < 5/7.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 6.5, 0.65
assert F(5, 14) < F(1, 2) < F(5, 7)


@figure("s5-same-not-fourteenths", size=(FULL, 1.6), alt="Two strips of the same length. The top strip has five of seven equal parts shaded and is named five sevenths. The bottom strip has five of fourteen equal parts shaded and is named five fourteenths. A dashed line at the middle shows that five sevenths is more than a half and five fourteenths is less.")
def not_fourteenths(c):
    kid(c)
    for row, n in enumerate((7, 14)):
        y = -row * 1.0
        strip(c, n, 5, at=(0, y), length=L, h=H)
        c.label((L + 0.35, y + H / 2), fr(5, n), pos="right", size="large")
    c.segment((L / 2, -1.2), (L / 2, H + 0.25), color="ink", width=0.9, dash="dashed")
    c.label((L / 2, H + 0.25), fr(1, 2), pos="above", size="large", gap=1.0)
