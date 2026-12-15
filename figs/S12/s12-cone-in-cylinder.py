"""S12, Chapter 12, fig:cone-in-cylinder. A ball of radius r inside a cylinder that fits round it: the cylinder has
the radius r and the height 2r, and the ball touches its top, its bottom and its side all round.

Method: s12kit_cone.cylinder() in glass colours with no top, then s12kit_cone.sphere(), then the rim of the top
over the ball. The code checks that the ball fits: the bottom and the top of the ball are at the heights 0 and 2r.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import GLASS, cylinder, ellipse, proj, sphere  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

R = 1.5
CEN = (0.0, 0.0, R)
assert CEN[2] - R == 0.0 and CEN[2] + R == 2 * R


@figure("s12-cone-in-cylinder", size=(HALF, 2.0), alt="A ball inside a cylinder that fits round it. The ball has the radius r, and the cylinder has the radius r and the height 2r.")
def in_cylinder(c):
    cylinder(c, (0.0, 0.0, 0.0), R, 2 * R, colors=GLASS, top=False)
    sphere(c, CEN, R)
    c.polygon(ellipse((0.0, 0.0, 2 * R), R), color="ink", width=0.8)
    p, q = proj(CEN), proj((R, 0, R))
    c.segment(p, q, width=0.6)
    c.point(p)
    c.label((p + q) / 2, "r", pos="above")
    x = proj((R, 0, 0))[0] + 0.5
    y0, y1 = proj((0, 0, 0))[1], proj((0, 0, 2 * R))[1]
    c.segment((x, y0), (x, y1), color="muted", width=0.5)
    c.label((x, (y0 + y1) / 2), "2r", pos="right")
