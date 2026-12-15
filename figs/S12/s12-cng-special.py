"""S12, Chapter 5, fig:cng-special. Three special quadrilaterals and their diagonals. (a) A rectangle: four right
angles and equal diagonals that halve each other. (b) A rhombus: four equal sides, and the diagonals cross at a
right angle. (c) A kite with AB = AD and CB = CD: the diagonal AC is the perpendicular bisector of BD.

Method: the rectangle is 3 by 1.8. The rhombus has the diagonals 3.4 and 2 along the axes. The kite has B and D at
(1, 1) and (1, -1), A = (0, 0) and C = (3, 0). The code checks the equal sides, the right angles and the halves.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, dist, draw_tri, mid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R = [P(0, 0), P(3, 0), P(3, 1.8), P(0, 1.8)]
H = [P(-1.7, 0), P(0, -1.0), P(1.7, 0), P(0, 1.0)]
K = [P(0, 0), P(1, -1), P(3, 0), P(1, 1)]
assert abs(dist(R[0], R[2]) - dist(R[1], R[3])) < 1e-9
assert all(abs(dist(H[i], H[(i + 1) % 4]) - dist(H[0], H[1])) < 1e-9 for i in range(4))
assert abs(angle_at(P(0, 0), H[0], H[1]) - 90) < 1e-9
assert dist(K[0], K[1]) == dist(K[0], K[3]) and abs(dist(K[2], K[1]) - dist(K[2], K[3])) < 1e-9
assert dist(mid(K[1], K[3]), P(1, 0)) < 1e-9


@figure("s12-cng-special", size=(WIDE, 1.4), panels=3, alt="Three panels. First, a rectangle with four right angles and both diagonals, each diagonal with two strokes. Second, a rhombus with four equal sides and its diagonals crossing at a right angle. Third, a kite ABCD with AB equal to AD and CB equal to CD; the diagonal AC crosses BD at its midpoint at a right angle.")
def special(a, b, c):
    draw_tri(a, R)
    for i in range(4):
        a.right_angle(R[i], R[(i + 1) % 4], R[(i + 3) % 4])
    a.segment(R[0], R[2])
    a.segment(R[1], R[3])
    for q in R:
        a.equal_marks(q, mid(R[0], R[2]), n=2)
    a.caption = "rectangle"

    draw_tri(b, H)
    b.segment(H[0], H[2])
    b.segment(H[1], H[3])
    for i in range(4):
        b.equal_marks(H[i], H[(i + 1) % 4], n=1)
    b.right_angle(P(0, 0), H[2], H[3])
    b.caption = "rhombus"

    draw_tri(c, K)
    c.segment(K[0], K[2])
    c.segment(K[1], K[3])
    c.equal_marks(K[0], K[1], n=1)
    c.equal_marks(K[0], K[3], n=1)
    c.equal_marks(K[2], K[1], n=2)
    c.equal_marks(K[2], K[3], n=2)
    c.right_angle(P(1, 0), K[2], K[3])
    c.points(K, ["A", "B", "C", "D"], pos=["left", "below", "right", "above"])
    c.caption = "kite"
