"""S12, Chapter 7, fig:sqr-sum-not. The root of a sum is not the sum of the roots: (a) a square of area 9 and a
square of area 16 side by side, whose sides together make 3 + 4 = 7; (b) a square of area 9 + 16 = 25, whose side
is 5, drawn to the same scale. The side 5 is shorter than 7.

Method: the code checks 3^2 + 4^2 = 25 = 5^2 and 5 < 3 + 4, and that (3 + 4)^2 = 49 is more than 25 by the two
rectangles 2 * 3 * 4 = 24.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import LIGHT, MID, square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

P, Q, R = 3, 4, 5
assert P * P + Q * Q == R * R and R < P + Q and (P + Q) ** 2 - R * R == 2 * P * Q


@figure("s12-sqr-sum-not", size=(WIDE, 2.4), panels=2, share=True, alt="Left: a square of area 9 next to a square of area 16; their sides together make 7. Right: one square of area 25 with the side 5, which is shorter than 7.")
def sumnot(a, b):
    square(a, 0, 0, P, fill=LIGHT, grid=1.0)
    square(a, P, 0, Q, fill=LIGHT, grid=1.0)
    a.label((P / 2, P / 2), "9", pos="center", size="large", halo=True)
    a.label((P + Q / 2, Q / 2), "16", pos="center", size="large", halo=True)
    a.brace((P + Q, -0.05), (0, -0.05), "3 + 4 = 7")
    a.caption = r"$\sqrt{9} + \sqrt{16} = 7$"

    square(b, 0, 0, R, fill=MID, grid=1.0)
    b.label((R / 2, R / 2), "25", pos="center", size="large", halo=True)
    b.brace((R, -0.05), (0, -0.05), "5")
    b.caption = r"$\sqrt{9 + 16} = 5$"
