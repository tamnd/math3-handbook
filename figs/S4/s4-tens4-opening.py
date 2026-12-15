"""S4, Chapter 4, fig:s4-tens4-opening. The opening story: Ben's school buys 36 boxes of 10 pencils. The boxes stand
in piles of 10: three full piles and a pile of 6. Ben and Kim stand next to them.

Method: the piles hold 10, 10, 10 and 6 boxes; the code checks that they make 36 boxes and 360 pencils.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_tens4 import FILL, LIGHT, THIN, child  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

PILES = [10, 10, 10, 6]
assert sum(PILES) == 36 and 10 * sum(PILES) == 360
BW, BH, GAP = 0.8, 0.16, 0.3


def box10(c, x, y):
    """A box of 10 pencils lying down: the box, and the ends of the pencils at the right."""
    c.polygon([(x, y), (x + BW, y), (x + BW, y + BH), (x, y + BH)], color="ink", width=THIN, fill=FILL)
    c.polygon([(x + BW - 0.16, y + 0.03), (x + BW - 0.04, y + 0.03), (x + BW - 0.04, y + BH - 0.03),
               (x + BW - 0.16, y + BH - 0.03)], color="ink", width=0.3, fill=LIGHT)
    c.label((x + 0.3, y + BH / 2), "10", pos="center", size="tiny")


@figure("s4-tens4-opening", size=(FULL, 2.3), alt="Ben and Kim next to piles of pencil boxes. Each box holds 10 pencils. There are three piles of 10 boxes and one pile of 6 boxes, 36 boxes in all.")
def opening(c):
    kid(c)
    child(c, 0.0, 0.0, "Ben")
    x = 0.9
    for n in PILES:
        for k in range(n):
            box10(c, x, k * (BH + 0.02))
        x += BW + GAP
    child(c, x + 0.5, 0.0, "Kim")
    c.text((x + 0.5, 2.25), "How many pencils?", size="normalsize")
