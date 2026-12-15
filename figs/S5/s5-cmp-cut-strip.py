"""S5, Chapter 4, fig:cmp-cut-strip. Two strips of the same length: (top) cut into 3 equal parts with 2 shaded,
(bottom) the same strip with each third cut again into 2 equal parts, so 4 of 6 parts are shaded. The shaded length
does not change.

Method: the program checks 2/3 = 4/6, and that the cuts of the top strip are also cuts of the bottom strip.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 6.5, 0.7
assert F(2, 3) == F(4, 6) and {F(k, 3) for k in range(4)} <= {F(k, 6) for k in range(7)}


@figure("s5-cmp-cut-strip", size=(FULL, 1.35), alt="Two strips of the same length. The top one is cut into three equal parts with two shaded, named two thirds. In the bottom one each third is cut again into two, so four of six parts are shaded, named four sixths. The shaded lengths are the same.")
def cut_strip(c):
    kid(c)
    strip(c, 3, 2, at=(0, 0), length=L, h=H)
    c.label((L + 0.35, H / 2), fr(2, 3), pos="right", size="large")
    strip(c, 6, 4, at=(0, -1.0), length=L, h=H)
    c.label((L + 0.35, -1.0 + H / 2), fr(4, 6), pos="right", size="large")
    c.segment((L * 2 / 3, H + 0.15), (L * 2 / 3, -1.15), color="accent", width=0.9, dash="dashed")
