"""S12, Chapter 12, fig:cone-opening. A paper cone and a round cup with the same width 6 cm and the same height 9 cm.
The cone stands on its point, with its round open top up, like the cup.

Method: s12kit_cone.cone() with h < 0 draws the cone on its point; s12kit_cone.cylinder() draws the cup. The two
solids have the same radius 3 and the same height 9, and the code checks that the top circles are at one level.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import cone, cylinder, proj  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R, H = 3.0, 9.0
CONE = (0.0, 0.0, H)
OC = (8.0, 0.0)


@figure("s12-cone-opening", size=(WIDE, 2.2), alt="A paper cone that stands on its point and a round cup. Both are 6 cm wide at the top and 9 cm high.")
def opening(c):
    rim, apex = cone(c, CONE, R, -H)
    lo, hi = cylinder(c, (0.0, 0.0, 0.0), R, H, o=OC)
    assert abs(proj((0, R, H))[1] - proj((0, R, H), OC)[1]) < 1e-9
    assert abs(apex[1] - proj((0, 0, 0))[1]) < 1e-9
    for o in ((0.0, 0.0), OC):
        a, b = proj((-R, 0, H), o), proj((R, 0, H), o)
        top = max(q[1] for q in hi) + 0.5
        c.segment((a[0], top), (b[0], top), color="muted", width=0.5)
        c.label(((a[0] + b[0]) / 2, top), "6 cm", pos="above", math=False)
    for x, pos in ((proj((-R, 0, 0))[0] - 0.8, "left"), (proj((R, 0, 0), OC)[0] + 0.8, "right")):
        y0, y1 = proj((0, 0, 0))[1], proj((0, 0, H))[1]
        c.segment((x, y0), (x, y1), color="muted", width=0.5)
        c.label((x, (y0 + y1) / 2), "9 cm", pos=pos, math=False)
