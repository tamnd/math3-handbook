"""S12, Chapter 4, fig:mov-find-centre. Finding the centre of a turn. The triangle A(4, 1), B(2, 4), C(4, 3) is
turned to A'(-1, 4), B'(-4, 2), C'(-3, 4). The centre is as far from A as from A', so it is on the perpendicular
bisector of AA'; in the same way it is on the perpendicular bisector of BB'. The two lines meet at the centre O.

Method: the images are computed with the formula of a quarter turn about (0, 0). The code checks that each
bisector passes through the middle of its segment at a right angle, and that both pass through O.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import close, draw_shape, mirror, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = (0.0, 0.0)
T = [(4, 1), (2, 4), (4, 3)]
IM = [turn(p, O, 90) for p in T]
assert all(close(q, r) for q, r in zip(IM, [(-1, 4), (-4, 2), (-3, 4)]))


def bisector(p, q, s0, s1):
    """The two ends of the perpendicular bisector of pq, at the parameters s0 and s1 from the middle."""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    d = (-(q[1] - p[1]), q[0] - p[0])
    return m, (m[0] + s0 * d[0], m[1] + s0 * d[1]), (m[0] + s1 * d[0], m[1] + s1 * d[1])


MA, A0, A1 = bisector(T[0], IM[0], 0.65, -0.3)
MB, B0, B1 = bisector(T[1], IM[1], 0.65, -0.3)
for m, e0, e1 in ((MA, A0, A1), (MB, B0, B1)):
    assert abs((e1[0] - e0[0]) * (O[1] - e0[1]) - (e1[1] - e0[1]) * (O[0] - e0[0])) < 1e-9


@figure("s12-mov-find-centre", size=(WIDE, 2.6), alt="A triangle ABC on the right and its turned image A prime B prime C prime on the left. Thin segments join A to A prime and B to B prime. A dashed line crosses each of them at its middle at a right angle, and the two dashed lines meet at the centre O.")
def mov_find_centre(c):
    c.grid(-5, 5, -1, 5, 1)
    draw_shape(c, T)
    draw_shape(c, IM, image=True)
    for p, q, m, e in ((T[0], IM[0], MA, A1), (T[1], IM[1], MB, B1)):
        c.segment(p, q, color="muted")
        c.right_angle(m, p, e)
    mirror(c, A0, A1)
    mirror(c, B0, B1)
    for p, s, pos in zip(T, "ABC", ("right", "above", "right")):
        c.point(p, s, pos=pos)
    for p, s, pos in zip(IM, "ABC", ("above", "left", "above")):
        c.point(p, s + "'", pos=pos)
    c.point(O, "O", pos="below")
