"""S12, Chapter 11, fig:cyl-cavalieri. The principle of Cavalieri. Two solids stand on one flat floor and have the
same height 3: an upright box with a square base of side 2, and a slanted cylinder with the radius r, where
pi r^2 = 4. A flat plane parallel to the floor cuts each solid. Both cuts (dark) have the area 4.

Method: s12kit_cyl.prism() and s12kit_cyl.cylinder(); the cuts are the base moved up to the height of the plane,
and the cut of the slanted cylinder also moves sideways in proportion to the height. The floor and the plane are
muted parallelograms. The code checks that the two cuts have the same area.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import CUT, E1, cylinder, ellipse, poly_area, prism, proj  # noqa: E402

from mhb.figlib import WIDE, figure, tint  # noqa: E402

S, H, Z = 2.0, 3.0, 1.7
R = math.sqrt(S * S / math.pi)
U = (E1[0] / math.hypot(E1[0], E1[1]), E1[1] / math.hypot(E1[0], E1[1]))
SLANT = 1.1
C0 = (4.2 * U[0], 4.2 * U[1], 0.0)
SQ = [(-1.0, -1.0, 0.0), (1.0, -1.0, 0.0), (1.0, 1.0, 0.0), (-1.0, 1.0, 0.0)]
assert abs(poly_area(SQ) - math.pi * R * R) < 1e-12
GLASS = (tint("accent", 0.93), tint("accent", 0.8), tint("accent", 0.88))


def plane(z):
    """The page corners of a part of the flat plane at the height z that holds both solids."""
    v = (-U[1], U[0])
    corners = ((-1.9, -1.6), (6.4, -1.6), (6.4, 1.9), (-1.9, 1.9))
    pts = [(a * U[0] + b * v[0], a * U[1] + b * v[1], z) for a, b in corners]
    return [proj(p) for p in pts]


@figure("s12-cyl-cavalieri", size=(WIDE, 2.2), alt="A box with a square base and a slanted cylinder stand on the same floor and have the same height. A flat plane parallel to the floor cuts both. The cut of the box is a square and the cut of the cylinder is a circle, and the two cuts are shaded dark and have equal areas.")
def cavalieri(c):
    c.polygon(plane(0.0), color="muted", width=0.4, fill=tint("muted", 0.95))
    prism(c, SQ, (0, 0, H), colors=GLASS)
    cylinder(c, C0, R, H, shift=(SLANT * U[0], SLANT * U[1]), colors=GLASS)
    c.polygon(plane(Z), color="muted", width=0.4, dash="dashed")
    c.polygon([proj((x, y, Z)) for x, y, _ in SQ], fill=CUT, width=0.8)
    t = Z / H
    c.polygon(ellipse((C0[0] + t * SLANT * U[0], C0[1] + t * SLANT * U[1], Z), R), fill=CUT, width=0.8)
