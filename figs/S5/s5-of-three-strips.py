"""S5, Chapter 8, fig:of-three-strips. 2/5 of 3: (a) three strips of one whole, each cut into 5 equal parts with 2
shaded; (b) the 6 shaded fifths put in a row on two wholes of the same length: 6/5.

Method: each whole gives 2 fifths, so 3 wholes give 3 x 2 = 6 fifths; the program checks 3 x 2/5 = 6/5 and draws
(b) from the count.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N, K, WHOLES = 5, 2, 3
assert WHOLES * F(K, N) == F(WHOLES * K, N) == F(6, 5)
L, H = 2.5, 0.55


@figure("s5-of-three-strips", size=(FULL, 1.7), panels=2, ratios=(1, 1.25), share=True, alt="Left: three strips cut into fifths, each with two fifths shaded. Right: two strips of the same length end to end, cut into fifths, with the first six fifths shaded.")
def three_strips(a, b):
    for k in (a, b):
        kid(k)
    for i in range(WHOLES):
        strip(a, N, K, at=(0, -i * 0.75), length=L, h=H)
    a.caption = ""
    strip(b, N, N, at=(0, -0.75), length=L, h=H)
    strip(b, N, WHOLES * K - N, at=(L, -0.75), length=L, h=H)
    b.segment((L, -0.75 - 0.15), (L, -0.75 + H + 0.15), color="ink", width=1.6)
    b.caption = ""
