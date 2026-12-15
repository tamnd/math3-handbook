"""S12, Chapter 12, fig:cone-slant. The slant height of a cone. (a) An upright cone with the radius r, the height h
and the slant height l, the length of a straight line on its side from the apex to the rim. (b) The right triangle
with the legs r and h and the long side l, taken out of the cone.

Method: s12kit_cone.cone() for (a); the height goes from the apex to the centre of the base and the radius from
the centre to a point of the rim that faces the reader, so the slant line from the apex to that point lies on the
visible side. (b) is drawn flat in the plane with the true lengths. The code checks that l^2 = r^2 + h^2 in both.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import D, cone, proj  # noqa: E402

from mhb.figlib import WIDE, figure, tint  # noqa: E402

R, H = 1.5, 3.0
L = math.hypot(R, H)
T = math.radians(-35.0)
RIM = np.array([R * math.cos(T), R * math.sin(T), 0.0])
APEX = np.array([0.0, 0.0, H])
assert RIM[:2] @ D[:2] > 0
assert abs(np.linalg.norm(APEX - RIM) ** 2 - (R * R + H * H)) < 1e-9
OB = np.array([3.0, -0.4])


@figure("s12-cone-slant", size=(WIDE, 1.9), alt="(a) A cone with the radius r from the centre of the base to the rim, the height h from the centre up to the apex, and the slant height l from the apex down the side to the rim. (b) The right triangle with the legs r and h and the long side l.")
def slant(c):
    cone(c, (0.0, 0.0, 0.0), R, H)
    o, a, q = proj((0, 0, 0)), proj(APEX), proj(RIM)
    c.segment(o, a, width=0.6, dash="dashed")
    c.segment(o, q, width=0.6, dash="dashed")
    c.segment(a, q, color="accent", width=1.2)
    c.right_angle(o, a, q, s=4.0)
    c.label((o + a) / 2, "h", pos="left")
    c.label((o + q) / 2, "r", pos="below")
    c.label((a + q) / 2, "l", pos="right")
    c.label((0.0, -1.5), "(a)", pos="center", math=False)
    p0, p1, p2 = OB, OB + (R, 0.0), OB + (0.0, H)
    assert abs(np.linalg.norm(p2 - p1) ** 2 - (R * R + H * H)) < 1e-9
    c.polygon([p0, p1, p2], fill=tint("accent", 0.86), width=0.8)
    c.segment(p1, p2, color="accent", width=1.2)
    c.right_angle(p0, p1, p2, s=4.0)
    c.label((p0 + p1) / 2, "r", pos="below")
    c.label((p0 + p2) / 2, "h", pos="left")
    c.label((p1 + p2) / 2, "l", pos="right")
    c.label((OB[0] + R / 2, -1.5), "(b)", pos="center", math=False)
