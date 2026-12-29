"""G26, Chapter 9, fig:jhne-contact. A body whose largest ellipse is the unit circle, with three contact points.

The regular triangle {x : <x, u_i> <= 1} has the contact points u_i at the angles -90, 30 and 150 degrees. The body
K cuts off its top corner by the line y = 3/2, which keeps away from the unit circle. The program checks that the
u_i are on the boundary of K, that the weights 2/3 give a John decomposition, and that the cut misses the circle.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

ANG = np.radians([-90.0, 30.0, 150.0])
U = np.stack([np.cos(ANG), np.sin(ANG)], axis=1)
C = np.full(3, 2 / 3)
assert np.allclose(sum(c * np.outer(u, u) for c, u in zip(C, U)), np.eye(2))
assert np.allclose(C @ U, 0)
CORNER = np.array([[-math.sqrt(3), -1.0], [math.sqrt(3), -1.0], [0.0, 2.0]])
assert np.allclose(CORNER @ U.T, [[1, -2, 1], [1, 1, -2], [-2, 1, 1]])
CUT = 1.5
assert CUT > 1                                    # the cut misses the unit circle
xc = (2 - CUT) / math.sqrt(3)                     # the cut meets the two upper sides at (+-xc, CUT)
K = np.array([CORNER[0], CORNER[1], [xc, CUT], [-xc, CUT]])
assert np.allclose(K[2] @ U[1], 1) and np.allclose(K[3] @ U[2], 1)
assert all(u[1] < CUT for u in U)

ALT = ("An equilateral triangle around the unit circle with its top corner cut off by a horizontal line; the cut "
       "part is drawn dashed. The circle touches the three sides at the points u_1 at the bottom, u_2 on the right "
       "and u_3 on the left. Arrows from the center to these points meet the sides at right angles.")


@figure("g26-jhne-contact", size=(WIDE, 2.6), alt=ALT)
def contact(c):
    c.polygon(np.array([K[2], CORNER[2], K[3]]), color="muted", dash="dashed", width=0.6)
    c.region(K, color="light", edge="ink")
    c.circle((0, 0), 1.0, color="accent")
    o = np.zeros(2)
    c.point(o, "0", pos="below left")
    for u, name, pos in zip(U, ("u_1", "u_2", "u_3"), ("below right", "right", "left")):
        c.arrow(o, u, color="accent")
        c.point(u, name, pos=pos)
    c.label((0.0, 1.27), "K", pos="center")
