"""S12, Chapter 5, fig:cng-letters. Two congruent triangles ABC and PQR in different positions. The same marks show
the parts that match: one stroke on AB and PQ, two on BC and QR, three on CA and RP, and one, two or three arcs on
the angles at A and P, B and Q, C and R.

Method: PQR is the image of ABC under the turn about (4.6, 0.4) through 140 degrees, slid by (0.8, 2.6). The code
checks that the sides and the angles match in the order of the letters.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, dist, draw_tri, mark_angle, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ABC = [P(0, 0), P(3.2, 0), P(1.0, 2.0)]
PQR = [turn(p, P(4.6, 0.4), 140) + P(0.8, 2.6) for p in ABC]
for i in range(3):
    j, k = (i + 1) % 3, (i + 2) % 3
    assert abs(dist(ABC[i], ABC[j]) - dist(PQR[i], PQR[j])) < 1e-9
    assert abs(angle_at(ABC[i], ABC[j], ABC[k]) - angle_at(PQR[i], PQR[j], PQR[k])) < 1e-9


def marks(ax, t):
    for i, n in ((0, 1), (1, 2), (2, 3)):
        ax.equal_marks(t[i], t[(i + 1) % 3], n=n)
        mark_angle(ax, t[i], t[(i + 1) % 3], t[(i + 2) % 3], n=i + 1, r=9)


@figure("s12-cng-letters", size=(WIDE, 1.9), alt="Two triangles ABC and PQR. The second is turned. Matching sides carry one, two or three strokes, and matching angles carry one, two or three arcs: A matches P, B matches Q and C matches R.")
def letters(a):
    draw_tri(a, ABC)
    draw_tri(a, PQR)
    marks(a, ABC)
    marks(a, PQR)
    a.points(ABC, ["A", "B", "C"], pos=["below left", "below right", "above"])
    a.points(PQR, ["P", "Q", "R"], pos=["above right", "above left", "below"])
