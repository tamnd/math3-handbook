"""S6, Chapter 8, fig:metric-practice-scales. Pictures for the exercises. (a) A straight scale from 0 to 2 kg with a
tick at each 0.1 kg and a pointer at 1.3 kg. (b) A jug of 1 L with a mark at each 100 mL and water at 450 mL, halfway
between two marks.

Method: the pointer and the water level are exact Fractions; asserts check the answers in the solutions (1.3 kg and
450 mL).
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import SHADE, dnumline, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

KG = F(13, 10)
WATER = 450
assert KG * 1000 == 1300 and WATER % 100 == 50


@figure("s6-metric-practice-scales", size=(WIDE, 2.2), panels=2, ratios=(2.6, 1), share=False, alt="A straight scale from 0 to 2 kilograms with a pointer, and a jug with marks every 100 millilitres and some water.")
def practice_scales(a, b):
    kid(a)
    kid(b)
    X = dnumline(a, 0, 2, "0.1", unit=2.6, label_every=5, major="0.5", size="normalsize", small="normalsize")
    a.path([(X(KG), 1.0), (X(KG), 0.12)], color="accent", width=1.4, arrow="->")
    a.text((X(2) + 0.45, -0.45), "kg", pos="right", size="normalsize")
    hj, wj = 3.0, 1.4
    rect(b, 0, 0, wj, hj * WATER / 1000, fill=SHADE, width=0)
    b.path([(0, hj + 0.25), (0, 0), (wj, 0), (wj, hj + 0.25)], color="ink", width=1.1)
    for v in range(100, 1001, 100):
        y = hj * v / 1000
        b.segment((wj - 0.3, y), (wj, y), color="ink", width=0.7)
        if v % 200 == 0:
            b.label((wj + 0.05, y), str(v), pos="right", size="normalsize", gap=1.0)
    b.text((wj + 0.1, hj + 0.5), "mL", pos="right", size="normalsize")
    a.caption = ""
    b.caption = ""
