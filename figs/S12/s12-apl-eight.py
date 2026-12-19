"""S12, Chapter 1, fig:apl-eight. The transversal t crosses the lines l and m at A and B and makes eight angles.
At each crossing the angles are numbered counterclockwise from the upper right: 1 to 4 at A and 5 to 8 at B. The
lines l and m are not parallel here: the names of the eight angles do not need parallel lines.

Method: l is at the direction 0 through A, m at the direction 10 through the origin, and t goes through A at 72
degrees; B is the crossing of t and m. Each number sits on the bisector of its angle. The code checks that the
four angles at each crossing add up to 360 degrees.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, full_line, kid, meet, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

LD, MD, TD = 0, 10, 72
A = (2.6, 1.9)
B = meet(A, TD, (0.0, 0.0), MD)


def rays(line):
    return [line, TD, line + 180, TD + 180]


for v, line in ((A, LD), (B, MD)):
    r = rays(line)
    assert abs(sum(between(r[k], r[(k + 1) % 4]) for k in range(4)) - 360) < 1e-9


@figure("s12-apl-eight", size=(WIDE, 2.4), alt="Two lines l and m, not parallel, and a transversal t that crosses them at A and B. The four angles at A are numbered 1 to 4 and the four angles at B are numbered 5 to 8, in the same positions.")
def apl_eight(c):
    kid(c)
    full_line(c, A, LD, 3.0, 3.0, name="l", pos="right")
    full_line(c, B, MD, 3.0, 3.0, name="m", pos="right")
    full_line(c, B, TD, 0.9, 3.0, name="t", pos="above")
    # each point name sits close to its point in the middle of the angle 2 (or 6), and the number of that angle
    # stands a little further out, so that the name touches neither line nor number
    for v, line, first, name in ((A, LD, 1, "A"), (B, MD, 5, "B")):
        r = rays(line)
        for k in range(4):
            mid = r[k] + between(r[k], r[(k + 1) % 4]) / 2
            c.label(polar(v, 0.62 if k == 1 else 0.5, mid), str(first + k), pos="center", color="accent")
            if k == 1:
                c.point(v)
                c.label(v, name, pos=mid, gap=1.2)
