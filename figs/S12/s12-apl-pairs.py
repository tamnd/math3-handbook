"""S12, Chapter 1, fig:apl-pairs. (a) Two angles next to each other on a straight line, 50 and 130 degrees: they are
supplementary. (b) Two supplementary angles that are not next to each other, 120 and 60 degrees. (c) Two angles
that fill a right angle, 35 and 55 degrees: they are complementary.

Method: each angle is drawn from its two directions; the code checks the sums 180, 180 and 90.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, full_line, kid, mark, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = (0.0, 0.0)
assert between(0, 50) + between(50, 180) == 180
assert between(0, 120) + between(0, 60) == 180
assert between(0, 35) + between(35, 90) == 90


@figure("s12-apl-pairs", size=(WIDE, 1.3), panels=3, share=True, alt="Three pictures. First, a ray on a straight line makes the angles 50 and 130 degrees. Second, two separate angles of 120 and 60 degrees. Third, a ray inside a right angle makes the angles 35 and 55 degrees.")
def apl_pairs(a, b, c):
    for cv in (a, b, c):
        kid(cv)
    full_line(a, O, 0, 1.6, 1.6)
    full_line(a, O, 50, 0, 1.4)
    mark(a, O, 0, 50, label=r"50^\circ", r=16)
    mark(a, O, 50, 180, label=r"130^\circ", r=12, color="ink")
    a.point(O)
    a.caption = "on a line"

    P, Q = (0.0, 0.0), (2.0, 0.0)
    full_line(b, P, 0, 0, 1.3)
    full_line(b, P, 120, 0, 1.3)
    full_line(b, Q, 0, 0, 1.3)
    full_line(b, Q, 60, 0, 1.3)
    mark(b, P, 0, 120, label=r"120^\circ", r=12, color="ink")
    mark(b, Q, 0, 60, label=r"60^\circ", r=16)
    b.caption = "apart"

    full_line(c, O, 0, 0, 1.2)
    full_line(c, O, 90, 0, 1.2)
    full_line(c, O, 35, 0, 1.2)
    mark(c, O, 0, 35, label=r"35^\circ", r=20)
    mark(c, O, 35, 90, label=r"55^\circ", r=14, color="ink")
    c.caption = "in a right angle"
