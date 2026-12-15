"""S5, Chapter 7, fig:mixed-regroup. Subtracting 1 3/4 from 3 1/4. (Top) 3 whole strips and 1 quarter. (Middle) one
whole is broken into 4 quarters: 2 wholes and 5 quarters, the same amount. (Bottom) 1 whole and 3 quarters are taken
away (hatched): 1 whole and 2 quarters are left.

Method: the program checks 3 1/4 = 2 + 5/4, that 1 whole and 3 quarters are taken, and 3 1/4 - 1 3/4 = 1 2/4; it
counts the shaded parts that are left in the bottom row.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, mixed, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

N = 4
TOP, TAKE = 3 + F(1, 4), 1 + F(3, 4)
assert TOP == 2 + F(5, 4) and TOP - TAKE == 1 + F(2, 4)
L, H, GAP, DY = 1.6, 0.55, 0.15, 0.95


def row(c, y, taken=False):
    """2 wholes, a whole in quarters and 1 quarter; when taken, the first whole and 3 of the quarters are hatched."""
    strip(c, 1, 0 if taken else 1, at=(0, y), length=L, h=H, hatched={0} if taken else ())
    strip(c, 1, 1, at=(L + GAP, y), length=L, h=H)
    strip(c, N, {3} if taken else N, at=(2 * (L + GAP), y), length=L, h=H, hatched={0, 1, 2} if taken else ())
    strip(c, N, 1, at=(3 * (L + GAP), y), length=L, h=H)


@figure("s5-mixed-regroup", size=(FULL, 2.6), alt="Three rows. Top: three whole strips and a strip with 1 quarter shaded, three and one quarter. Middle: the third whole is now cut into 4 shaded quarters, so the row is two wholes and five quarters. Bottom: the same row with the first whole and three of the five quarters hatched as taken away; one whole and two quarters are left.")
def regroup(c):
    kid(c)
    for i in range(3):
        strip(c, 1, 1, at=(i * (L + GAP), 0), length=L, h=H)
    strip(c, N, 1, at=(3 * (L + GAP), 0), length=L, h=H)
    row(c, -DY)
    row(c, -2 * DY, taken=True)
    xr = 4 * (L + GAP) + 0.1
    labels = [mixed(TOP), "2" + fr(5, 4), mixed(TOP - TAKE).replace(fr(1, 2), fr(2, 4)) + "\\text{ left}"]
    for k, t in enumerate(labels):
        c.label((xr, -k * DY + H / 2), t, pos="right")
