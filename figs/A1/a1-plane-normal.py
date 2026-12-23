"""A1, Chapter 1, fig:plane-normal.

The plane through P = (3,0,0), Q = (0,2,0), R = (0,0,1) and its normal n = (2,3,6): 2x + 3y + 6z = 6.

The method: n = (Q - P) x (R - P) = (2, 3, 6), and the program checks that P, Q, R satisfy 2x + 3y + 6z = 6. The
normal is drawn from the centre of the triangle PQR, with the mark of the right angle between n and R - Q.
"""

import numpy as np

from mhb.figlib import figure

P, Q, R = np.array([3, 0, 0]), np.array([0, 2, 0]), np.array([0, 0, 1])
N = np.cross(Q - P, R - P)
assert tuple(N) == (2, 3, 6) and all(N @ X == 6 for X in (P, Q, R))
C = (P + Q + R) / 3
TIP = C + 2.0 * N / np.linalg.norm(N)


def right_mark(c, at, d1, d2, size=0.22):
    """The small square of a right angle at `at` between the directions d1 and d2, drawn in space."""
    a = at + size * d1 / np.linalg.norm(d1)
    b = a + size * d2 / np.linalg.norm(d2)
    c.path([a, b, at + size * d2 / np.linalg.norm(d2)], width=0.5)     # on top: the mark touches the arrow


ALT = ("Axes x, y, z with P, Q and R on them. The shaded triangle PQR is labelled 2x + 3y + 6z = 6, with arrows PQ "
       "and PR on two sides. The arrow n = (2, 3, 6) rises from inside the triangle, with a right-angle mark at its "
       "foot.")


@figure("a1-plane-normal", size=(3.5, 2.5), view=(35, 14), alt=ALT)
def plane_normal(c):
    assert abs(N @ (R - Q)) < 1e-12
    c.axes3((3.6, 2.9, 2.4))
    c.polygon3([P, Q, R], k=0.85, opacity=0.85, edge="accent")
    c.arrow3(P, Q)
    c.arrow3(P, R)
    c.label((P + Q) / 2, r"\vec{PQ}", pos="below")
    c.label((P + R) / 2, r"\vec{PR}", pos="above left")
    right_mark(c, C, N, R - Q, size=0.3)
    c.arrow3(C, TIP, color="accent", width=1.2, label=r"\mathbf{n} = (2,3,6)", pos="right")
    for X, name, where in [(P, "P", "below left"), (Q, "Q", "below right"), (R, "R", "above left")]:
        c.point(X, name, pos=where)
    c.label((Q + R) / 2, "2x + 3y + 6z = 6", pos="right", color="accent")
