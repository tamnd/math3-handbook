"""S12, Chapter 12, fig:cone-net. The net of a cone with the radius 3 and the slant height 5. The curved side
opens out to a sector of a circle with the radius 5. The arc of the sector is as long as the rim of the base,
2 pi times 3, so the angle of the sector is 360 times 3/5 = 216 degrees. The base is a circle of radius 3.

Method: the sector is drawn in the plane, symmetric about the downward direction; the base circle touches the arc
at the angle -30 degrees. The code checks that the arc length of the sector equals the circumference of the base,
and that the area of the sector is pi r l.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))

from mhb.figlib import WIDE, figure, tint  # noqa: E402

R, L = 3.0, 5.0
ANG = 360.0 * R / L
A0, A1 = 270.0 - ANG / 2, 270.0 + ANG / 2
assert abs(math.radians(ANG) * L - 2 * math.pi * R) < 1e-9
assert abs(ANG / 360 * math.pi * L * L - math.pi * R * L) < 1e-9
T = math.radians(-30.0)
C2 = np.array([(L + R) * math.cos(T), (L + R) * math.sin(T)])


@figure("s12-cone-net", size=(WIDE, 1.8), alt="The net of a cone: a sector of a circle with the radius l = 5 and an angle of 216 degrees, and beside it a circle with the radius r = 3 that touches the arc of the sector. The arc of the sector has the length 2 pi r.")
def net(c):
    a = np.radians(np.linspace(A0, A1, 120))
    arc = [(L * math.cos(t), L * math.sin(t)) for t in a]
    c.polygon([(0.0, 0.0)] + arc, fill=tint("accent", 0.8), width=0.8)
    c.circle(C2, R, fill=tint("accent", 0.62), color="ink", width=0.8)
    c.point((0.0, 0.0))
    end = np.array(arc[0])
    c.label(end / 2, "l = 5", pos="above")
    c.angle((0.0, 0.0), arc[0], arc[-1], label="216^\\circ", r=10.0)
    mid = np.array((L * math.cos(math.radians(215)), L * math.sin(math.radians(215))))
    c.label(mid, "2\\pi r", pos="left")
    c.segment(C2, C2 + (R, 0.0), width=0.6)
    c.point(C2)
    c.label(C2 + (R / 2, 0.0), "r = 3", pos="above")
