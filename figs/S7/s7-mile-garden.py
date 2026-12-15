"""S7, back matter, fig:s7-mile-garden. Question 15 of the milestone check. A rectangular garden 12 m long and 8 m
wide with a round pond of radius 2 m. The fence round the garden is 40 m; the grass covers
12 x 8 - 3.14 x 2 x 2 = 96 - 12.56 = 83.44 square metres.

Method: the pond lies inside the garden (an assert checks it), and the answers are computed with 3.14 for pi.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_mile import LIGHT, dim, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LEN, WID, R, O = 12, 8, 2, (8.0, 4.0)
assert O[0] + R <= LEN and O[0] - R >= 0 and O[1] + R <= WID and O[1] - R >= 0
assert 2 * (LEN + WID) == 40 and abs(LEN * WID - 3.14 * R * R - 83.44) < 1e-9


@figure("s7-mile-garden", size=(WIDE, 1.65), alt="A rectangular garden 12 m long and 8 m wide with grass, and a round pond of radius 2 m inside it.")
def mile_garden(c):
    kid(c)
    c.polygon([(0, 0), (LEN, 0), (LEN, WID), (0, WID)], fill=LIGHT, width=0.9)
    c.circle(O, R, fill="white", width=0.9)
    c.point(O, r=1.5)
    c.segment(O, (O[0] + R, O[1]), color="ink", width=0.8)
    c.text((O[0] + R / 2, O[1]), "2 m", pos="above", size="normalsize")
    c.text((3.5, 4.5), "grass", size="normalsize")
    c.text(O, "pond", pos="below", size="normalsize")
    dim(c, (0, 0), (LEN, 0), "12 m", "below")
    dim(c, (0, 0), (0, WID), "8 m", "left")
