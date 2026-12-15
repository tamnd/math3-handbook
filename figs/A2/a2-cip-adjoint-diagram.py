"""A2, Chapter 8, fig:cip-adjoint-diagram. The four subspaces of an operator and its adjoint.

T is the map of R^2 with the matrix A = (1/5)[[2, 4], [1, 2]] of rank 1, the real picture of Section 8.4. Panel (a)
is the domain V with ker T, the line of (2, -1), and range T^*, the line of (1, 2). Panel (b) is the target W with
range T, the line of (2, 1), and ker T^*, the line of (1, -2). In each panel the two lines are perpendicular. The
vector v = (1, 1) splits into a part in ker T and a part in range T^*, and Tv = (1.2, 0.6) depends only on the second
part. The method: the program computes the four subspaces from A and A^T with numpy and checks that ker T is the
orthogonal complement of range T^* and ker T^* is the orthogonal complement of range T, as Section 8.4 proves.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.array([[2.0, 4.0], [1.0, 2.0]]) / 5
ker, row = np.array([2.0, -1.0]), np.array([1.0, 2.0])
col, lker = np.array([2.0, 1.0]), np.array([1.0, -2.0])
assert np.allclose(A @ ker, 0) and np.allclose(A.T @ lker, 0)
assert np.isclose(np.linalg.det(np.column_stack([A.T @ np.array([1.0, 0.0]), row])), 0)   # range T^* = line of row
assert np.isclose(np.linalg.det(np.column_stack([A @ np.array([1.0, 0.0]), col])), 0)     # range T = line of col
assert ker @ row == 0 and col @ lker == 0
v = np.array([1.0, 1.0])
vr = (v @ row) / (row @ row) * row
vk = v - vr
assert np.allclose(A @ v, (1.2, 0.6)) and np.allclose(A @ vr, A @ v)

ALT = ("Two planes side by side. Left, the plane V: two perpendicular lines through 0, ker T and range T*, and a "
       "coloured vector v with dashed lines to its parts on the two lines. Right, the plane W: two perpendicular "
       "lines through 0, range T and ker T*, and a coloured vector Tv on the line range T.")

L = 1.7


def line(cv, d, name, pos):
    e = d / np.linalg.norm(d)
    cv.segment(-L * e, L * e, color="muted", width=style.CTRL)
    cv.label(L * e, name, pos=pos, size="footnotesize")


@figure("a2-cip-adjoint-diagram", size=(FULL, 2.3), panels=2, alt=ALT)
def adjoint_diagram(a, b):
    for cv in (a, b):
        cv.view(-2.1, 2.1, -1.75, 1.85)
    line(a, ker, r"\ker T", "right")
    line(a, row, r"\operatorname{range} T^*", "above")
    a.right_angle((0, 0), ker, row)
    a.arrow((0, 0), v, color="accent", width=style.CURVE, label="v", pos="right")
    a.segment(v, vr, dash="dashed", width=style.CONSTR)
    a.segment(v, vk, dash="dashed", width=style.CONSTR)
    a.point(vr, r"v_1", pos="left", r=1.3)
    a.point(vk, r"v_0", pos="below", r=1.3)
    a.caption = "the space $V$"
    line(b, col, r"\operatorname{range} T", "right")
    line(b, lker, r"\ker T^*", "below")
    b.right_angle((0, 0), col, lker)
    tv = A @ v
    b.arrow((0, 0), tv, color="accent", width=style.CURVE, label=r"Tv = Tv_1", pos="above left")
    b.caption = "the space $W$"
