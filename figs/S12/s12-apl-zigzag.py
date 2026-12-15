"""S12, Chapter 1, fig:apl-zigzag. A bent path between two parallel lines. The point P lies between l and m; the
segment PC meets l at 40 degrees and the segment PE meets m at 30 degrees. The dashed line k through P is parallel
to l and m, and it cuts the angle CPE into 40 and 30 degrees, so the angle CPE is 70 degrees.

Method: l is y = 2, m is y = 0, P = (2, 1). C and E are found from the angles 40 and 30; the code checks the angle
CPE = 70 from the directions of the rays.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, direction, full_line, kid, mark, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

P = (2.0, 1.0)
C = (P[0] - 1.0 / math.tan(math.radians(40)), 2.0)
E = (P[0] - 1.0 / math.tan(math.radians(30)), 0.0)
dc, de = direction(P, C), direction(P, E)
assert abs(between(dc, de) - 70) < 1e-9 and abs(between(180, de) - 30) < 1e-9 and abs(between(dc, 180) - 40) < 1e-9


@figure("s12-apl-zigzag", size=(WIDE, 1.9), alt="Two parallel lines l and m. A point P lies between them. The segment from P to C on l makes 40 degrees with l, and the segment from P to E on m makes 30 degrees with m. A dashed line through P is parallel to both, and the angle at P is marked with a question mark.")
def apl_zigzag(c):
    kid(c)
    full_line(c, (-0.6, 2.0), 0, 0, 4.0, name="l", pos="right")
    full_line(c, (-0.6, 0.0), 0, 0, 4.0, name="m", pos="right")
    par_marks(c, (2.9, 2.0), 0)
    par_marks(c, (2.9, 0.0), 0)
    c.path([C, P, E], color="ink", width=1.4)
    full_line(c, P, 180, 0.0, 2.6, name="k", pos="left", color="muted", dash="dashed")
    mark(c, C, direction(C, P), 360, label=r"40^\circ", r=15)
    mark(c, E, 0, direction(E, P), label=r"30^\circ", r=17)
    mark(c, P, dc, de, label="?", r=12, color="ink")
    c.point(C, "C", pos="above")
    c.point(E, "E", pos="below")
    c.point(P, "P", pos="right")
