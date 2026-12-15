"""S12, Chapter 11, fig:cyl-parts-cylinder. (a) An upright cylinder with the radius r of its base and its height h;
the dashed axis joins the centres of the two ends. (b) A slanted cylinder: its height h is the distance between the
planes of the two ends, measured at a right angle to them, not the length of the slanted side.


Method: s12kit_cyl.cylinder(); in (b) the top is moved sideways by 1.2. The height in (b) is drawn as a dashed line
from the centre of the top straight down to the plane of the base. The code checks that the slanted side is longer
than the height.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import E1, cylinder, proj  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R, H, S = 1.0, 2.4, 1.2
U = (E1[0] / math.hypot(E1[0], E1[1]), E1[1] / math.hypot(E1[0], E1[1]))
assert math.hypot(S, H) > H


@figure("s12-cyl-parts-cylinder", size=(WIDE, 2.2), panels=2, alt="Two cylinders. The first stands upright, with the radius r drawn on the top end and the height h along a dashed axis. The second is slanted: its top end sits to the right of its base, and a dashed line from the centre of the top straight down to the floor shows the height h.")
def parts_cylinder(a, b):
    cylinder(a, (0, 0, 0), R, H)
    top = proj((0, 0, H))
    a.segment(proj((0, 0, 0)), top, color="muted", dash="dashed", width=0.5)
    a.point(top)
    rim = proj((R * U[0], R * U[1], H))
    a.segment(top, rim, width=0.8)
    a.label((top + rim) / 2, "r", pos="above")
    a.label(proj((0, 0, H / 2)), "h", pos="right")
    a.caption = "upright"
    shift = (S * U[0], S * U[1])
    cylinder(b, (0, 0, 0), R, H, shift=shift)
    ctop = proj((shift[0], shift[1], H))
    foot = proj((shift[0], shift[1], 0))
    b.point(ctop)
    b.segment(ctop, foot, color="ink", dash="dashed", width=0.6)
    b.segment(proj((0, 0, 0)), foot, color="muted", dash="dashed", width=0.5)
    b.right_angle(foot, proj((0, 0, 0)), ctop, s=4)
    b.label((ctop + foot) / 2, "h", pos="right")
    b.caption = "slanted"
