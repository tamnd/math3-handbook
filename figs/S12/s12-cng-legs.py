"""S12, Chapter 5, fig:cng-legs. Two right triangles on a grid with the same two legs, 3 and 2. The second is the
first after a quarter turn and a slide.

Method: the first triangle has the corners (0, 0), (3, 0), (3, 2) with the right angle at (3, 0). The second has
(6, 0), (6, 3), (4, 3) with the right angle at (6, 3). The code checks the legs and that the long sides are equal.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, dist, draw_tri  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

T1 = [P(0, 0), P(3, 0), P(3, 2)]
T2 = [P(6, 0), P(6, 3), P(4, 3)]
assert abs(angle_at(T1[1], T1[0], T1[2]) - 90) < 1e-9 and abs(angle_at(T2[1], T2[0], T2[2]) - 90) < 1e-9
assert dist(T1[0], T1[1]) == dist(T2[0], T2[1]) == 3 and dist(T1[1], T1[2]) == dist(T2[1], T2[2]) == 2
assert abs(dist(T1[0], T1[2]) - dist(T2[0], T2[2])) < 1e-9


@figure("s12-cng-legs", size=(HALF, 1.4), alt="A grid with two right triangles. The first has a horizontal leg of 3 and a vertical leg of 2. The second has a vertical leg of 3 and a horizontal leg of 2. Both right angles are marked.")
def legs(a):
    a.grid(-0.5, 6.5, -0.5, 3.5, color="light")
    for t in (T1, T2):
        draw_tri(a, t)
        a.right_angle(t[1], t[0], t[2])
    a.text((1.5, 0), "3", pos="below")
    a.text((3, 1), "2", pos="right")
    a.text((6, 1.5), "3", pos="right")
    a.text((5, 3), "2", pos="above")
