"""S7, Chapter 4, fig:symm-point-image. A triangle ABC and its mirror image A'B'C' in a line of symmetry. The
dashed segment from A to A' crosses the line at a right angle at M, and AM = MA' (equal marks).

Method: the image points come from reflect(); the asserts check the right angle and the equal halves.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, kid, mirror, reflect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

M0, M1 = (0.0, -0.3), (0.0, 3.0)
A, B, C = (-2.2, 2.2), (-0.7, 1.6), (-1.8, 0.4)
A2, B2, C2 = (reflect(p, M0, M1) for p in (A, B, C))
MID = ((A[0] + A2[0]) / 2, (A[1] + A2[1]) / 2)
assert abs(MID[0]) < 1e-9 and abs(math.dist(A, MID) - math.dist(MID, A2)) < 1e-9
assert abs((A2[0] - A[0]) * (M1[0] - M0[0]) + (A2[1] - A[1]) * (M1[1] - M0[1])) < 1e-9


@figure("s7-symm-point-image", size=(WIDE, 1.6), alt="A triangle ABC on the left of a line of symmetry and its mirror image A'B'C' on the right. A dashed segment joins A to A'. It crosses the line at M at a right angle, and its two halves are marked equal.")
def symm_point_image(c):
    kid(c, "normalsize")
    mirror(c, M0, M1)
    c.polygon([A, B, C], fill=LIGHT, width=0.9)
    c.polygon([A2, B2, C2], fill=LIGHT, width=0.9)
    c.segment(A, A2, color="muted", width=0.7, dash="dashed")
    c.right_angle(MID, A2, M1, s=5)
    c.equal_marks(A, MID, n=1)
    c.equal_marks(MID, A2, n=1)
    for p, n, pos in ((A, "A", "left"), (B, "B", "below"), (C, "C", "left")):
        c.point(p, r=1.5)
        c.label(p, n, pos=pos)
    for p, n, pos in ((A2, "A'", "right"), (B2, "B'", "below left"), (C2, "C'", "right")):
        c.point(p, r=1.5)
        c.label(p, n, pos=pos)
    c.label(MID, "M", pos="below right")
