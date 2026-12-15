"""A2, Chapter 4, fig:inv-projection-pair. The projection P onto U along W, and I - P onto W along U.

U is the line of (3, 1) and W the line of (-1, 2). For v = (2, 3), Pv and (I - P)v are the parts of v on U and on
W, and they add to v. The method: the program builds P = M diag(1, 0) M^-1, checks P^2 = P, (I - P)^2 = I - P,
P(I - P) = 0, and that the two parts lie on U and on W.
"""

import numpy as np

from mhb.figlib import HALF, figure, style


def cross2(p, q):
    return p[0] * q[1] - p[1] * q[0]


DU, DW = np.array([3.0, 1.0]), np.array([-1.0, 2.0])
M = np.column_stack([DU, DW])
P = M @ np.diag([1.0, 0.0]) @ np.linalg.inv(M)
I2 = np.eye(2)
assert np.allclose(P @ P, P) and np.allclose((I2 - P) @ (I2 - P), I2 - P) and np.allclose(P @ (I2 - P), 0)
V = np.array([2.0, 3.0])
PV, QV = P @ V, (I2 - P) @ V
assert abs(cross2(PV, DU)) < 1e-12 and abs(cross2(QV, DW)) < 1e-12
assert np.allclose(PV + QV, V)

ALT = ("Two lines U and W through the origin. An arrow v is the diagonal of a parallelogram whose sides are Pv on "
       "U and (I - P)v on W.")


@figure("a2-inv-projection-pair", size=(HALF + 0.6, 2.2), alt=ALT)
def projection_pair(c):
    c.segment(-0.3 * DU, 1.3 * DU, color="accent", width=style.CURVE)
    c.segment(-0.5 * DW, 1.6 * DW, color="accent", width=style.CURVE)
    c.label(1.3 * DU, "U", pos="right", color="accent")
    c.label(1.6 * DW, "W", pos="above", color="accent")
    c.segment(PV, V, color="muted", width=style.CONSTR, dash="dashed")
    c.segment(QV, V, color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((0, 0), PV, label="Pv", pos="below right")
    c.arrow((0, 0), QV, label="(I - P)v", pos="left")
    c.arrow((0, 0), V, label="v", pos="above right")
