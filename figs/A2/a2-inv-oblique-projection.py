"""A2, Chapter 4, fig:inv-oblique-projection. An oblique and an orthogonal projection of the same vector.

U is the x-axis and W the line of (2, 1). P = [[1, -2], [0, 0]] projects onto U along W, and the orthogonal
projection is [[1, 0], [0, 0]]. The vector v = (1, 1.4) goes to Pv = (-1.8, 0) along W, and to (1, 0) at a right
angle. The method: the program builds P from the formula M diag(1, 0) M^-1 and checks P^2 = P, PW = 0 and that
v - Pv is parallel to W.
"""

import numpy as np

from mhb.figlib import FULL, figure, style


def cross2(p, q):
    return p[0] * q[1] - p[1] * q[0]


DU, DW = np.array([1.0, 0.0]), np.array([2.0, 1.0])
M = np.column_stack([DU, DW])
P = M @ np.diag([1.0, 0.0]) @ np.linalg.inv(M)
assert np.allclose(P, [[1, -2], [0, 0]])
assert np.allclose(P @ P, P) and np.allclose(P @ DW, 0)
V = np.array([1.0, 1.4])
PV = P @ V
assert abs(cross2(V - PV, DW)) < 1e-12
Q = np.array([[1.0, 0.0], [0.0, 0.0]])
QV = Q @ V

ALT = ("Two panels. Left: a horizontal line U, a slanted line W, an arrow v and its projection Pv on U, reached by "
       "a dashed segment parallel to W. Right: the same U and v, and the orthogonal projection, reached by a "
       "vertical dashed segment with a right angle mark.")


@figure("a2-inv-oblique-projection", size=(FULL, 1.9), panels=2, alt=ALT)
def oblique(a, b):
    for c in (a, b):
        c.view(-2.8, 2.6, -0.5, 1.7)
        c.segment((-2.6, 0), (2.2, 0), color="muted", width=style.CTRL)
        c.label((2.2, 0), "U", pos="right", color="muted")
        c.arrow((0, 0), V, label="v", pos="above")
    a.segment(-0.6 * DW, 1.0 * DW, color="muted", width=style.CTRL)
    a.label(1.0 * DW, "W", pos="above right", color="muted")
    a.segment(V, PV, color="muted", width=style.CONSTR, dash="dashed")
    a.arrow((0, 0), PV, color="accent", width=style.CURVE, label="Pv", pos="below")
    a.caption = "onto $U$ along $W$"
    b.segment(V, QV, color="muted", width=style.CONSTR, dash="dashed")
    b.right_angle(QV, (2, 0), V)
    b.arrow((0, 0), QV, color="accent", width=style.CURVE, label="Pv", pos="below")
    b.caption = "orthogonal projection onto $U$"
