"""C8, Chapter 6, fig:rigb-frames. The space frame, the body frame and one point.

The position is R = R(e_3, 40 deg) R(e_1, 25 deg) R(e_3, -15 deg). The point has the body components b = (0.7, 0.5, 0.6),
so x = R b = 0.7 R e_1 + 0.5 R e_2 + 0.6 R e_3. The program asserts that R is a rotation, that the dashed path along the
body axes ends at x, and that R^T x = b.
"""

import numpy as np
from rigbkit import DEG, euler_rotation

from mhb.figlib import figure, style

R = euler_rotation(40 * DEG, 25 * DEG, -15 * DEG)
B = np.array([0.7, 0.5, 0.6])
X = R @ B
assert np.allclose(R.T @ R, np.eye(3)) and abs(np.linalg.det(R) - 1) < 1e-12
PATH = [np.zeros(3), 0.7 * R[:, 0], 0.7 * R[:, 0] + 0.5 * R[:, 1], X]
assert np.allclose(PATH[2] + 0.6 * R[:, 2], X) and np.allclose(R.T @ X, B)

ALT = ("Two frames with one origin. The thin arrows e_1, e_2, e_3 are the space frame. The thick arrows R e_1, R e_2, "
       "R e_3 are the body frame, turned and tilted. A dashed path starts at 0.7 on R e_1, goes 0.5 along R e_2 and 0.6 "
       "along R e_3 to a point, which is x = R b.")


@figure("c8-rigb-frames", size=(3.7, 2.7), view=(20, 24), alt=ALT)
def frames(c):
    o = np.zeros(3)
    for k, pos in enumerate(("below left", "below", "above")):
        e = np.eye(3)[k]
        c.arrow(o, 1.25 * e, color="muted", width=style.VECTOR)
        c.label(1.25 * e, rf"\mathbf{{e}}_{k + 1}", pos=pos, color="muted", gap=3)
    for k, pos in enumerate(("below left", "right", "above left")):
        c.arrow(o, 1.15 * R[:, k], color="ink", width=1.4)
        c.label(1.15 * R[:, k], rf"R\mathbf{{e}}_{k + 1}", pos=pos, gap=3)
    c.path(PATH[1:], color="accent", width=style.VECTOR, dash="dashed")
    c.point(PATH[1], color="accent", r=1.4)
    c.point(X, color="accent", r=2.2)
    c.label(X, r"\mathbf{x} = R\mathbf{b}", pos="above right", color="accent", gap=3)
