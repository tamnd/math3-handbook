"""S12, Chapter 12, fig:cone-archimedes. The idea of Archimedes for the volume of a ball. (a) A half ball with the
radius r stands on its flat face. (b) A cylinder with the radius r and the height r, with a cone cut out of it: the
apex of the cone is at the centre of the bottom, and its base is the top of the cylinder. A plane at the height z
cuts (a) in a disc and (b) in a ring (dark). The two cuts have the same area.

Method: s12kit_cone.hemisphere() and s12kit_cone.cylinder() in glass colours; the hole is a pale grey cone, its
outline the hull of the top rim and the apex, with two muted lines from the rim to the apex. A muted bar measures z.
The disc has the radius sqrt(r^2 - z^2); the ring lies between the radii z and r. The code checks that the two cuts
have equal areas.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import CUT, GLASS, cylinder, ellipse, hemisphere, hull, proj  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

R, Z = 2.0, 0.9
S = math.sqrt(R * R - Z * Z)
assert abs(math.pi * S * S - (math.pi * R * R - math.pi * Z * Z)) < 1e-12
OB = (5.6, 0.0)
HOLE = tint("muted", 0.93)


def zbar(c, o):
    """A muted bar beside the solid that measures the height z of the cut."""
    x = proj((R, 0, 0), o)[0] + 0.6
    y0, y1 = proj((0, 0, 0), o)[1], proj((0, 0, Z), o)[1]
    c.segment((x, y0), (x, y1), color="muted", width=0.5)
    for y in (y0, y1):
        c.segment((x - 0.1, y), (x + 0.1, y), color="muted", width=0.5)
    c.label((x, (y0 + y1) / 2), "z", pos="right")


@figure("s12-cone-archimedes", size=(FULL, 2.0), alt="(a) A half ball of radius r on its flat face, cut by a plane at the height z in a dark disc. (b) A cylinder of radius r and height r with a cone cut out of it, the point of the cone at the bottom. The plane at the same height cuts it in a dark ring.")
def archimedes(c):
    hemisphere(c, (0.0, 0.0, 0.0), R, colors=GLASS)
    c.polygon(ellipse((0.0, 0.0, Z), S), fill=CUT, width=0.8)
    o = proj((0, 0, 0))
    c.segment(o, proj((R, 0, 0)), width=0.6)
    c.label((o + proj((R, 0, 0))) / 2, "r", pos="below")
    zbar(c, (0.0, 0.0))
    c.label(proj((0, -R, 0)) + (0, -0.6), "(a)", pos="center", math=False)
    lo, hi = cylinder(c, (0.0, 0.0, 0.0), R, R, o=OB, colors=GLASS, top=False)
    apex = proj((0, 0, 0), OB)
    c.polygon(hull(hi + [apex]), fill=HOLE, color=None)
    c.polygon(hi, color="ink", width=0.8)
    for x in (-R, R):
        c.segment(proj((x, 0, R), OB), apex, color="muted", width=0.6)
    c.polygon(ellipse((0.0, 0.0, Z), R, OB), fill=CUT, width=0.8)
    c.polygon(ellipse((0.0, 0.0, Z), Z, OB), fill=HOLE, width=0.8)
    a, b = proj((0, 0, R), OB), proj((R, 0, R), OB)
    c.segment(a, b, width=0.6)
    c.label((a + b) / 2, "r", pos="above")
    zbar(c, OB)
    c.label(proj((0, -R, 0), OB) + (0, -0.6), "(b)", pos="center", math=False)
