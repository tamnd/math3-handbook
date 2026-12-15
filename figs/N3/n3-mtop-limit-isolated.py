"""N3, Chapter 2, fig:mtop-limit-isolated.

The set A = [0, 1) u {2} u {4 - 1/n : n >= 1} on the line, and below it the set of its limit points, [0, 1] u {4}.
The isolated points of A are 2 and the points 4 - 1/n.

The method: the program lists the drawn points 4 - 1/n for n <= 14, and checks with exact fractions that the gap
from 4 - 1/n to its nearest other point of A is positive, so each is isolated, while the gaps to 4 tend to 0.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

SEQ = [4 - F(1, n) for n in range(1, 15)]
assert SEQ[0] == 3 and SEQ[1] == F(7, 2)
gaps = [min(abs(a - b) for b in SEQ + [F(2)] if b != a) for a in SEQ]
assert all(g > 0 for g in gaps)
assert all(4 - a == F(1, n) for n, a in enumerate(SEQ, 1))
assert min(2 - 1, SEQ[0] - 2) == 1                  # 2 is at distance 1 from the rest of A
ALT = ("Two number lines from 0 to 4. On the upper line, labelled A, a thick segment runs from a filled dot at 0 to "
       "a hollow dot at 1; there is a filled dot at 2, and filled dots at 3, 3.5, 3.67 and so on crowd towards a "
       "hollow dot at 4. On the lower line, labelled limit points of A, a thick segment runs from 0 to 1 with both ends "
       "filled, and there is a filled dot at 4.")


@figure("n3-mtop-limit-isolated", size=(FULL, 1.5), alt=ALT)
def limits(c):
    c.view(-0.9, 5.9, -1.6, 0.6)
    c.number_line(0, 4, step=1, y=0.0, labels=False, over=0.3)
    c.segment((0, 0), (1, 0), color="series1", width=2.2)
    c.point((0, 0), color="series1")
    c.point((1, 0), color="series1", hollow=True)
    c.point((2, 0), color="series1")
    for a in SEQ:
        c.point((float(a), 0), color="series1", r=1.5)
    c.point((4, 0), color="series1", hollow=True)
    c.text((4.45, 0), "$A$", pos="right")
    c.number_line(0, 4, step=1, y=-1.0, labels=True, over=0.3)
    c.segment((0, -1), (1, -1), color="series2", width=2.2)
    c.point((0, -1), color="series2")
    c.point((1, -1), color="series2")
    c.point((4, -1), color="series2")
    c.text((4.45, -1), "limit points", pos="right", size="footnotesize")
