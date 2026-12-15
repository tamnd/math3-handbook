"""A2, Chapter 4, fig:inv-flag. A flag 0 in V1 in V2 in R^3.

V1 is the line of v1 = (1, 0.15, 0) and V2 the plane of v1 and v2 = (0.2, 1, 0.25). Each space of the flag holds the
one before it, and the dimensions go up by one. The method: the program checks that v1 and v2 are independent and
that v1 lies in V2 (the rank of v1, v2 is 2, and adding v1 again keeps it 2).
"""

import numpy as np

from mhb.figlib import HALF, figure, style

V1 = np.array([1.0, 0.15, 0.0])
V2 = np.array([0.2, 1.0, 0.25])
assert np.linalg.matrix_rank(np.column_stack([V1])) == 1
assert np.linalg.matrix_rank(np.column_stack([V1, V2])) == 2
assert np.linalg.matrix_rank(np.column_stack([V1, V2, 1.7 * V1])) == 2      # V1 lies in V2
O = np.zeros(3)
VIEW = (-55, 22)

ALT = ("A tilted plane V2 through the origin, a line V1 in it, and two arrows v1 on the line and v2 in the plane. "
       "A note says that V3 is all of R3.")


@figure("a2-inv-flag", size=(HALF + 0.6, 2.2), view=VIEW, alt=ALT)
def flag(c):
    s, t = 1.5, 1.3
    corners = [-s * V1 - t * V2, s * V1 - t * V2, s * V1 + t * V2, -s * V1 + t * V2]
    c.polygon3(corners, k=0.88, edge="muted")
    c.segment3(-1.45 * V1, 1.45 * V1, color="accent", width=style.CURVE)
    c.label(1.45 * V1, "V_1", pos="below", color="accent")
    c.label(corners[2], "V_2", pos="right", color="muted")
    c.arrow3(O, V1, label="v_1", pos="above")
    c.arrow3(O, V2, label="v_2", pos="right")
    c.point(O, "0", pos="below left")
    c.label(corners[3] + np.array([0.0, 0.0, 0.3]), "V_3 = \\mathbb{R}^3", pos="right", color="muted")
