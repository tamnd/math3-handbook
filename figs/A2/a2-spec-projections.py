"""A2, Chapter 9, fig:spec-projections. The spectral decomposition T = 3P_1 + P_2 acting on a vector.

T = [[2, 1], [1, 2]] has the eigenvalue 3 on the line of u_1 = (1, 1)/sqrt 2 and the eigenvalue 1 on the line of
u_2 = (1, -1)/sqrt 2. The vector v = (1.6, 0.4) splits as P_1 v = (1, 1) plus P_2 v = (0.6, -0.6), and
Tv = 3 P_1 v + P_2 v = (3.6, 2.4). The method: the program builds P_k = u_k u_k^T, checks P_1 + P_2 = I,
P_1 P_2 = 0, T = 3P_1 + P_2, and the three vectors above.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

T = np.array([[2.0, 1.0], [1.0, 2.0]])
u1, u2 = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)
P1, P2 = np.outer(u1, u1), np.outer(u2, u2)
assert np.allclose(P1 + P2, np.eye(2)) and np.allclose(P1 @ P2, 0) and np.allclose(3 * P1 + P2, T)
v = np.array([1.6, 0.4])
p1, p2, Tv = P1 @ v, P2 @ v, T @ v
assert np.allclose(p1, [1, 1]) and np.allclose(p2, [0.6, -0.6]) and np.allclose(Tv, [3.6, 2.4])

ALT = ("Two dashed perpendicular lines through the origin along the diagonals. A black arrow v splits into its two "
       "projections on the lines. The projection on the rising line is stretched three times, and the sum of the "
       "stretched part and the other projection is the coloured arrow Tv.")


@figure("a2-spec-projections", size=(WIDE, 2.5), alt=ALT)
def projections(cv):
    cv.view(-0.6, 4.2, -1.1, 3.4)
    cv.line((0, 0), (1, 1), color="muted", dash="dashed")
    cv.line((0, 0), (1, -1), color="muted", dash="dashed")
    cv.right_angle((0, 0), (1, 1), (1, -1), s=5)
    cv.label((-0.45, -0.45), r"\lambda = 3", pos="below right", size="footnotesize")
    cv.label((-0.45, 0.45), r"\lambda = 1", pos="above right", size="footnotesize")
    cv.construction(tuple(v), tuple(p1), dash="dashed")
    cv.construction(tuple(v), tuple(p2), dash="dashed")
    cv.construction(tuple(Tv), tuple(3 * p1), dash="dashed")
    cv.arrow((0, 0), tuple(p1), color="ink", label=r"P_1v", pos="above left")
    cv.arrow((0, 0), tuple(p2), color="ink", label=r"P_2v", pos="below")
    cv.arrow((0, 0), tuple(3 * p1), color="muted", label=r"3P_1v", pos="above left")
    cv.arrow((0, 0), tuple(v), color="ink", width=style.CURVE, label="v", pos="below right")
    cv.arrow((0, 0), tuple(Tv), color="accent", width=style.CURVE, label="Tv", pos="right")
