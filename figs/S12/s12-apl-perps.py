"""S12, Chapter 1, fig:apl-perps. Three facts from the test for parallel lines. (a) Two lines m and n that are both
perpendicular to l are parallel. (b) Through a point P that is not on l there is one line perpendicular to l: it is
the parallel through P to a perpendicular k at a point A of l. (c) If the lines a and b met at a point P, there
would be two parallels to c through P; so two lines parallel to c are parallel to each other.

Method: in (a) and (b) the lines are horizontal and vertical, and the right angles are marked. In (c), c is y = 0
and a and b go through P = (1.6, 1.3) at the directions 0 and 14 degrees, a drawing of a case that cannot happen.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import full_line, kid, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

PB = (1.6, 1.4)
FOOT = (PB[0], 0.0)
KA = (0.3, 0.0)
PC = (1.6, 1.3)
assert FOOT[0] == PB[0] and KA[1] == 0.0


@figure("s12-apl-perps", size=(WIDE, 1.8), panels=3, share=True, alt="Three pictures. First, two vertical lines m and n stand on a horizontal line l with right angles. Second, a point P above a line l, with a dashed perpendicular k at a point A of l and the perpendicular from P through its foot. Third, a line c and two lines a and b that cross at a point P above it.")
def apl_perps(a, b, c):
    for cv in (a, b, c):
        kid(cv)
    full_line(a, (0.0, 0.0), 0, 0.3, 2.6, name="l", pos="right")
    for x, name in ((0.5, "m"), (1.8, "n")):
        full_line(a, (x, 0.0), 90, 0.3, 1.5, name=name, pos="above")
        a.right_angle((x, 0.0), (x + 1, 0.0), (x, 1.0), s=7)
        par_marks(a, (x, 0.9), 90)

    full_line(b, (0.0, 0.0), 0, 0.3, 2.6, name="l", pos="right")
    full_line(b, KA, 90, 0.3, 1.5, name="k", pos="above", color="muted", dash="dashed")
    full_line(b, FOOT, 90, 0.3, 1.8, color="accent")
    b.right_angle(KA, (KA[0] + 1, 0.0), (KA[0], 1.0), s=7, color="muted")
    b.right_angle(FOOT, (FOOT[0] + 1, 0.0), (FOOT[0], 1.0), s=7, color="accent")
    b.point(PB, "P", pos="right")
    b.point(KA, "A", pos="below right")

    full_line(c, (0.0, 0.0), 0, 0.3, 2.9, name="c", pos="right")
    full_line(c, PC, 0, 1.9, 1.3, name="a", pos="right")
    full_line(c, PC, 14, 1.9, 1.0, name="b", pos="above")
    par_marks(c, (0.8, 0.0), 0)
    par_marks(c, (0.4, PC[1]), 0)
    par_marks(c, polar(PC, -1.3, 14), 14)
    c.point(PC, "P", pos="above")
