"""C17, Chapter 3, fig:cvsd-cycle. The rotation R(x1, x2) = (-x2, x1) is monotone but not cyclically monotone.

The cycle x0 = (1, 0), x1 = (0, 1), x2 = (-1, 0) has the sum <x1 - x0, R x0> + <x2 - x1, R x1> + <x0 - x2, R x2>
= 1 + 1 + 0 = 2, twice the area of the triangle. The field R x is drawn at the three points, at half length.
"""

import numpy as np

from mhb.figlib import FULL, figure


def rot(x):
    return np.array([-x[1], x[0]], dtype=float)


PTS = [np.array(p, dtype=float) for p in ((1, 0), (0, 1), (-1, 0))]
TERMS = [float(np.dot(PTS[(i + 1) % 3] - PTS[i], rot(PTS[i]))) for i in range(3)]
assert TERMS == [1.0, 1.0, 0.0]
U, V = PTS[1] - PTS[0], PTS[2] - PTS[0]
AREA = 0.5 * abs(U[0] * V[1] - U[1] * V[0])
assert AREA == 1.0 and sum(TERMS) == 2 * AREA
for x in PTS:                                                     # monotone: <x - u, Rx - Ru> = 0
    for u in PTS:
        assert float(np.dot(x - u, rot(x) - rot(u))) == 0.0

ALT = ("Three dots at (1, 0), (0, 1) and (-1, 0) form a shaded triangle, with arrows along its sides from (1, 0) to "
       "(0, 1), to (-1, 0) and back. At each dot a short arrow shows the rotated vector: up at (1, 0), left at "
       "(0, 1), and down at (-1, 0).")


@figure("c17-cvsd-cycle", size=(FULL, 2.3), alt=ALT)
def cycle(c):
    c.view(-1.75, 1.75, -0.8, 1.6)
    c.region([tuple(p) for p in PTS], color="accent", k=0.88)
    for i in range(3):
        p, q = PTS[i], PTS[(i + 1) % 3]
        c.arrow(p + 0.06 * (q - p), q - 0.06 * (q - p), color="ink", width=0.8)
    for p in PTS:
        c.arrow(p, p + 0.5 * rot(p), color="accent", width=1.2)
    names = (("x_0", "below"), ("x_1", "above right"), ("x_2", "above left"))
    for p, (name, pos) in zip(PTS, names):
        c.point(tuple(p), name, pos=pos, r=1.7)
    c.label((1.0, 0.5), r"R x_0", pos="right", color="accent")
    c.label((-0.5, 1.0), r"R x_1", pos="above", color="accent")
    c.label((-1.0, -0.5), r"R x_2", pos="left", color="accent")
