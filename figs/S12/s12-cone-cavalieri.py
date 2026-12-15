"""S12, Chapter 12, fig:cone-cavalieri. A cone and a square pyramid stand on one floor. Their bases have the same
area 4, and they have the same height 3. A plane parallel to the floor cuts each solid, and the two cuts (dark)
again have equal areas.

Method: s12kit_cone.pyramid() and s12kit_cone.cone() in glass colours, as fig:cyl-cavalieri of Chapter 11 does
for a box and a cylinder. Each cut is the base shrunk toward the axis by the factor (h - z)/h. The code checks that
the bases have equal areas and that the two cuts have equal areas.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import CUT, E1, GLASS, cone, ellipse, poly_area, proj, pyramid  # noqa: E402

from mhb.figlib import WIDE, figure, tint  # noqa: E402

S, H, Z = 2.0, 3.0, 1.3
K = (H - Z) / H
R = math.sqrt(S * S / math.pi)
U = (E1[0] / math.hypot(E1[0], E1[1]), E1[1] / math.hypot(E1[0], E1[1]))
C0 = (4.0 * U[0], 4.0 * U[1], 0.0)
SQ = [(-1.0, -1.0, 0.0), (1.0, -1.0, 0.0), (1.0, 1.0, 0.0), (-1.0, 1.0, 0.0)]
CUTSQ = [(K * x, K * y, Z) for x, y, _ in SQ]
assert abs(poly_area(SQ) - math.pi * R * R) < 1e-12
assert abs(poly_area(CUTSQ) - math.pi * (K * R) ** 2) < 1e-12


def plane(z):
    """The page corners of a part of the flat plane at the height z that holds both solids."""
    v = (-U[1], U[0])
    corners = ((-1.9, -1.6), (6.0, -1.6), (6.0, 1.9), (-1.9, 1.9))
    return [proj((a * U[0] + b * v[0], a * U[1] + b * v[1], z)) for a, b in corners]


@figure("s12-cone-cavalieri", size=(WIDE, 2.2), alt="A square pyramid and a cone stand on the same floor. Their bases have equal areas and they have the same height. A flat plane parallel to the floor cuts both. The cut of the pyramid is a small square and the cut of the cone is a small circle, and the two cuts are dark and have equal areas.")
def cavalieri(c):
    c.polygon(plane(0.0), color="muted", width=0.4, fill=tint("muted", 0.95))
    pyramid(c, SQ, (0.0, 0.0, H), colors=GLASS)
    cone(c, C0, R, H, colors=GLASS)
    c.polygon(plane(Z), color="muted", width=0.4, dash="dashed")
    c.polygon([proj(p) for p in CUTSQ], fill=CUT, width=0.8)
    c.polygon(ellipse((C0[0], C0[1], Z), K * R), fill=CUT, width=0.8)
