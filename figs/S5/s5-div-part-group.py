"""S5, Chapter 10, fig:fdiv-part-group. 3/4 divided by 2/4: a strip cut into 4 equal parts with 3 shaded; a brace under
the first 2 quarters reads "1 group" and a brace under the third quarter reads "1/2 group".

Method: 3 quarters in groups of 2 quarters make 3/2 = 1 1/2 groups; the program checks (3/4) / (2/4) = 3/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

N, A, B, L, H = 4, 3, 2, 7.0, 0.8
assert F(A, N) / F(B, N) == F(3, 2)


@figure("s5-div-part-group", size=(WIDE, 1.4), alt="A strip cut into four quarters with the first three shaded. A brace under the first two quarters reads one group; a brace under the third quarter reads one half group.")
def part_group(c):
    kid(c)
    xs = strip(c, N, A, length=L, h=H, labels="unit")
    c.brace((xs[2], -0.1), (xs[0], -0.1), r"1\ \text{group}")
    c.brace((xs[3], -0.1), (xs[2], -0.1), r"\frac{1}{2}\ \text{group}")
