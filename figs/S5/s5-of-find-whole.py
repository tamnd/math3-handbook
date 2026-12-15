"""S5, Chapter 8, fig:of-find-whole. Find the whole when 2/3 of it is 10. (a) A bar of 3 equal units with the first 2
shaded; a brace under them reads 10 and a brace over the bar reads ?. (b) The same bar with 5 in each unit and 15 over
the bar.

Method: 2 units are 10, so 1 unit is 10 / 2 = 5, and 3 units are 3 x 5 = 15; the program checks that 2/3 of 15 is 10.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import bar_model, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PART, K, N = 10, 2, 3
UNIT = PART // K
WHOLE = N * UNIT
assert F(K, N) * WHOLE == PART


@figure("s5-of-find-whole", size=(FULL, 1.6), panels=2, share=True, alt="Left: a bar of three equal parts with two parts shaded; a brace under the two parts reads 10, and the whole bar has a question mark. Right: the same bar with 5 in each part, and 15 over the bar.")
def find_whole(a, b):
    for k in (a, b):
        kid(k)
    bar_model(a, [1] * N, labels=[None] * N, unit=0.9, h=0.7, shade={0, 1}, total="?", under=[(0, K, str(PART))])
    a.caption = ""
    bar_model(b, [1] * N, labels=[str(UNIT)] * N, unit=0.9, h=0.7, shade={0, 1}, total=str(WHOLE),
              under=[(0, K, str(PART))])
    b.caption = ""
