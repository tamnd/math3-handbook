"""S12, Chapter 5, fig:cng-pairs. Four pairs of triangles for an exercise. The marks show the parts that are known to
be equal. (a) Three pairs of sides. (b) Two sides and the angle between them. (c) Two sides and an angle that is not
between them. (d) Two angles and a side that is not between them.

Method: each pair is one triangle and its image under a turn and a slide, so the marks are true. In (c) the second
triangle is the other crossing of the circle, as in fig:cng-not-tests, so it is not congruent to the first. The code
checks the marked parts of each pair.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, dist, draw_tri, mark_angle, polar, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

T = [P(0, 0), P(2.4, 0), P(0.7, 1.5)]
U = [turn(p, P(0, 0), 200) + P(4.6, 1.2) for p in T]
for i in range(3):
    assert abs(dist(T[i], T[(i + 1) % 3]) - dist(U[i], U[(i + 1) % 3])) < 1e-9

# (c): angle 30 at A, AB = 3, BC = 1.8; the two crossings of the arm with the circle about B
A, B = P(0, 0), P(3, 0)
c30 = math.cos(math.radians(30))
ts = [3 * c30 - math.sqrt(9 * c30 ** 2 - 9 + 1.8 ** 2), 3 * c30 + math.sqrt(9 * c30 ** 2 - 9 + 1.8 ** 2)]
SA = [A, B, polar(A, ts[1], 30)]
SB = [p + P(3.6, 0) for p in (A, B, polar(A, ts[0], 30))]
assert abs(dist(SA[1], SA[2]) - 1.8) < 1e-9 and abs(dist(SB[1], SB[2]) - 1.8) < 1e-9
assert abs(angle_at(SB[0], SB[1], SB[2]) - 30) < 1e-9


def pair(ax, t, u, sides, angles):
    for q in (t, u):
        draw_tri(ax, q)
        for i, n in sides:
            ax.equal_marks(q[i], q[(i + 1) % 3], n=n)
        for i, n in angles:
            mark_angle(ax, q[i], q[(i + 1) % 3], q[(i + 2) % 3], n=n, r=8)


@figure("s12-cng-pairs", size=(WIDE, 2.6), panels=4, cols=2, alt="Four panels, each with two triangles and marks. First, three pairs of equal sides. Second, two pairs of equal sides and the equal angles between them. Third, two pairs of equal sides and an equal angle that is not between them. Fourth, two pairs of equal angles and a pair of equal sides that is not between them.")
def pairs(a, b, c, d):
    pair(a, T, U, [(0, 1), (1, 2), (2, 3)], [])
    a.caption = "pair 1"
    pair(b, T, U, [(0, 1), (2, 2)], [(0, 1)])
    b.caption = "pair 2"
    pair(c, SA, SB, [(0, 1), (1, 2)], [(0, 1)])
    c.caption = "pair 3"
    pair(d, T, U, [(1, 1)], [(0, 1), (1, 2)])
    d.caption = "pair 4"
