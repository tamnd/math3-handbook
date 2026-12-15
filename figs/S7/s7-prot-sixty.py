"""S7, Chapter 2, fig:prot-sixty. The circle of the Babylonians: six equal triangles with their corners at the
centre fill a full turn, so each corner at the centre is 60 degrees and 6 x 60 = 360.

Method: the six outer corners are the points at 0, 60, ..., 300 degrees on a circle of radius 1.8; asserts check
that each side of the hexagon has the length of the radius, so the six triangles have equal sides.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import LIGHT, SHADE, kid, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O, R = (0.0, 0.0), 1.8
P = [polar(O, R, 60 * k) for k in range(6)]
for k in range(6):
    assert abs(math.dist(P[k], P[(k + 1) % 6]) - R) < 1e-9
assert 6 * 60 == 360


@figure("s7-prot-sixty", size=(WIDE, 2.0), alt="A circle with six equal triangles inside it; the six corners at the centre are each 60 degrees.")
def prot_sixty(c):
    kid(c)
    c.circle(O, R, width=0.6, color="muted")
    for k in range(6):
        c.polygon([O, P[k], P[(k + 1) % 6]], fill=SHADE if k % 2 == 0 else LIGHT, width=0.8)
        c.text(polar(O, 0.55, 60 * k + 30), "60°", size="scriptsize")
    c.point(O, r=1.5)
    c.text((3.9, 0.4), "6 × 60° = 360°", size="normalsize")
