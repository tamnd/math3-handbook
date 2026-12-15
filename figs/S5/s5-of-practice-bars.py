"""S5, Chapter 8, fig:of-practice-bars. Bar models for the exercises: (a) a bar for 30 in 6 equal units with 5
shaded and a ? under them; (b) a bar of 5 equal units with 2 shaded, 14 under them and a ? over the bar.

Method: (a) one unit is 30 / 6 = 5, so 5 units are 25; (b) 2 units are 14, so 1 unit is 7 and 5 units are 35. The
program checks both answers of the solutions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import bar_model, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert F(5, 6) * 30 == 25 and F(2, 5) * 35 == 14


@figure("s5-of-practice-bars", size=(FULL, 1.6), panels=2, share=True, alt="Left: a bar for 30 in six equal parts with five shaded and a question mark under them. Right: a bar of five equal parts with two shaded, 14 under them, and a question mark over the whole bar.")
def practice_bars(a, b):
    for k in (a, b):
        kid(k)
        k.caption = ""
    bar_model(a, [1] * 6, unit=0.5, h=0.7, shade=set(range(5)), total="30", under=[(0, 5, "?")])
    bar_model(b, [1] * 5, unit=0.6, h=0.7, shade={0, 1}, total="?", under=[(0, 2, "14")])
