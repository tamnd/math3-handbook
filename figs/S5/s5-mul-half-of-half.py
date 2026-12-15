"""S5, Chapter 9, fig:mul-half-of-half. A half of a half: (a) a strip cut into 2 equal parts, one shaded; (b) the same
strip with the shaded half cut again into 2 equal parts, one of them hatched; a brace shows that the hatched part is
1/4 of the whole strip.

Method: the cuts of (b) are at 1/4, 1/2 of the strip; the program checks 1/2 of 1/2 = 1/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, hatch, kid, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 4.0, 0.8
assert F(1, 2) * F(1, 2) == F(1, 4)


@figure("s5-mul-half-of-half", size=(FULL, 1.5), panels=2, share=True, alt="Left: a strip cut into two halves with the first half shaded. Right: the same strip cut into four quarters; the first two are shaded and the first quarter is also hatched, with a brace reading one quarter.")
def half_of_half(a, b):
    for k in (a, b):
        kid(k)
    strip(a, 2, 1, length=L, h=H, labels=[fr(1, 2), ""])
    a.caption = ""
    strip(b, 4, 2, length=L, h=H)
    hatch(b, 0, 0, L / 4, H)
    b.brace((L / 4, -0.1), (0, -0.1), fr(1, 4))
    b.caption = ""
