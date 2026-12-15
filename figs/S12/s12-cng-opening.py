"""S12, Chapter 5, fig:cng-opening. Frames of rods joined by bolts at the corners: (a) a triangle of rods 4, 3 and 3;
(b) a square of four rods of 3; (c) the same four rods pushed over into a rhombus with an angle of 60 degrees.

Method: the triangle has the base 4 and the apex above its midpoint at the height sqrt(9 - 4). The square has the
side 3. The pushed frame keeps the four sides of 3 and has the angle 60 degrees at its lower left corner. The code
checks that each rod keeps its length.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, dist, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

T = [P(0, 0), P(4, 0), P(2, 5 ** 0.5)]
S = [P(0, 0), P(3, 0), P(3, 3), P(0, 3)]
R = [P(0, 0), P(3, 0), P(3, 0) + polar(P(0, 0), 3, 60), polar(P(0, 0), 3, 60)]
assert abs(dist(T[0], T[2]) - 3) < 1e-9 and abs(dist(T[1], T[2]) - 3) < 1e-9
for q in (S, R):
    assert all(abs(dist(q[i], q[(i + 1) % 4]) - 3) < 1e-9 for i in range(4))
assert abs(angle_at(R[0], R[1], R[3]) - 60) < 1e-9


def frame(ax, pts):
    for i in range(len(pts)):
        ax.segment(pts[i], pts[(i + 1) % len(pts)], width=2.4)
    for p in pts:
        ax.point(p, r=2.4)


@figure("s12-cng-opening", size=(WIDE, 1.7), panels=3, alt="Three frames of rods with bolts at the corners. The first is a triangle with rods of 4, 3 and 3. The second is a square with four rods of 3. The third is the same four rods pushed over into a slanted shape with an angle of 60 degrees.")
def opening(a, b, c):
    frame(a, T)
    a.text((2, 0), "4", pos="below")
    a.text((1, 5 ** 0.5 / 2), "3", pos="above left")
    a.text((3, 5 ** 0.5 / 2), "3", pos="above right")
    a.caption = "three rods"

    frame(b, S)
    b.text((1.5, 0), "3", pos="below")
    b.caption = "four rods"

    frame(c, R)
    c.text((1.5, 0), "3", pos="below")
    c.angle(R[0], R[1], R[3], label=r"60^\circ", r=12)
    c.caption = "the four rods pushed over"
