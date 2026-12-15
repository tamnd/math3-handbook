"""S5, Chapter 4, fig:cmp-opening. Two jugs of the same size with juice: (a) jug A is filled to 3/4 of its height,
with a mark at each quarter; (b) jug B is filled to 5/7 of its height, with a mark at each seventh. The two levels are
close, so the eye cannot tell which is higher.

Method: the jugs have the same height H; the levels are 3/4 H and 5/7 H, computed as Fractions. The program checks that
the difference is 1/28 of the height, so the two levels differ by less than one twentieth of the jug.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import SHADE, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

H, W = 2.8, 1.5
A, B = F(3, 4), F(5, 7)
assert A - B == F(1, 28) and A - B < F(1, 20)


def jug(c, q, n):
    kid(c)
    rect(c, 0, 0, W, float(q) * H, fill=SHADE, width=0.0, color=SHADE)
    c.path([(0, H), (0, 0), (W, 0), (W, H)], color="ink", width=1.2)
    for k in range(1, n):
        y = H * k / n
        c.segment((W - 0.25, y), (W, y), color="ink", width=0.6)
    c.segment((0, float(q) * H), (W, float(q) * H), color="ink", width=0.6)


@figure("s5-cmp-opening", size=(FULL, 2.5), panels=2, share=True, alt="Two jugs of the same size with juice. Jug A has marks at each quarter and is filled to the third mark. Jug B has marks at each seventh and is filled to the fifth mark. The two levels look almost the same.")
def opening(a, b):
    jug(a, A, 4)
    a.caption = "jug A"
    jug(b, B, 7)
    b.caption = "jug B"
