"""S5, milestone check, fig:s5-mile-shapes. Four shapes for "which shows 3/4?". (a) A square in 4 equal parts with 3
shaded. (b) A strip in 4 parts that are not equal, with 3 shaded. (c) A round cake in 8 equal slices with 6 shaded.
(d) A strip in 3 equal parts with 2 shaded.

Method: (a) 3/4; (b) not equal parts; (c) 6/8 = 3/4; (d) 2/3; the program checks 6/8 = 3/4 and 2/3 != 3/4.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, cut_strip, kid, pie, square, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert F(6, 8) == F(3, 4) and F(2, 3) != F(3, 4)


@figure("s5-mile-shapes", size=(FULL, 1.5), panels=4, cols=4, alt="Four shapes. (a) A square cut into four equal squares, three shaded. (b) A strip cut into four parts of different lengths, three shaded. (c) A round cake cut into eight equal slices, six shaded. (d) A strip cut into three equal parts, two shaded.")
def mile_shapes(a, b, c, d):
    for k in (a, b, c, d):
        kid(k)
        k.caption = ""
    square(a, 2, 2, shade=cells(range(2), range(2)) - {(1, 1)}, w=2.2)
    cut_strip(b, [0.15, 0.45, 0.7], shade={0, 1, 2}, length=3.2, h=1.0)
    pie(c, 8, 6, r=1.1)
    strip(d, 3, 2, length=3.2, h=1.0)
