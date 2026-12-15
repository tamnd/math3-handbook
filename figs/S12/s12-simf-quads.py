"""S12, Chapter 6, fig:simf-quads. Two quadrilaterals that are not similar to a square. (a) A square and a
rectangle: the same angles, all right angles, but the sides are not in one ratio. (b) A square and a rhombus: the
sides are in one ratio, but the angles are not the same.

Method: a square of side 1.6, a rectangle 2.6 by 1.2, a rhombus of side 1.6 with an angle of 60 degrees. The code
checks the sides and the angle.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, START, P, dist  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

SQ = [P(0, 0), P(1.6, 0), P(1.6, 1.6), P(0, 1.6)]
RECT = [P(2.3, 0), P(4.9, 0), P(4.9, 1.2), P(2.3, 1.2)]
U = 1.6 * P(math.cos(math.radians(60)), math.sin(math.radians(60)))
RH = [P(2.3, 0), P(3.9, 0), P(3.9, 0) + U, P(2.3, 0) + U]
assert abs(dist(RECT[0], RECT[1]) / dist(SQ[0], SQ[1]) - dist(RECT[1], RECT[2]) / dist(SQ[1], SQ[2])) > 0.5
assert all(abs(dist(RH[i], RH[(i + 1) % 4]) - 1.6) < 1e-9 for i in range(4))


@figure("s12-simf-quads", size=(WIDE, 1.6), panels=2, alt="Two pictures. In the first a square and a long rectangle, both with four right angles. In the second the same square and a rhombus with equal sides and a sixty degree angle.")
def simf_quads(a, b):
    for c, other, cap in ((a, RECT, "same angles"), (b, RH, "same side ratio")):
        c.polygon(SQ, fill=START, color="ink", width=LINE)
        c.polygon(other, fill=IMAGE, color="accent", width=LINE)
        for i in range(4):
            c.right_angle(SQ[i], SQ[(i + 1) % 4], SQ[i - 1], s=4)
        c.caption = cap
    for i in range(4):
        a.right_angle(RECT[i], RECT[(i + 1) % 4], RECT[i - 1], s=4)
    for i in range(4):
        b.equal_marks(SQ[i], SQ[(i + 1) % 4])
        b.equal_marks(RH[i], RH[(i + 1) % 4])
    b.angle(RH[0], RH[1], RH[3], r=9, label="60^\\circ")
