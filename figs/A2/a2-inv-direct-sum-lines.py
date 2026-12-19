"""A2, Chapter 4, fig:inv-direct-sum-lines. The plane as the direct sum of two lines U and W.

U is the line of (3, 1) and W the line of (1, 2). The vector v = (4, 3) is u + w with u = (3, 1) and w = (1, 2), the
sides of a parallelogram. The method: the program solves for the two parts and checks that the solution is unique
(a nonzero determinant).
"""

import numpy as np

from mhb.figlib import HALF, figure, style

DU, DW = np.array([3.0, 1.0]), np.array([1.0, 2.0])
V = np.array([4.0, 3.0])
M = np.column_stack([DU, DW])
assert abs(np.linalg.det(M)) > 1e-9                         # U + W is direct: U and W meet only at 0
a, b = np.linalg.solve(M, V)
assert np.allclose([a, b], [1.0, 1.0])
UU, WW = a * DU, b * DW

ALT = ("Two lines U and W through the origin of the plane. An arrow v = (4, 3) is the diagonal of a parallelogram "
       "with sides u = (3, 1) on U and w = (1, 2) on W.")


@figure("a2-inv-direct-sum-lines", size=(HALF + 0.6, 2.2), alt=ALT)
def direct_sum_lines(c):
    c.segment(-0.45 * DU, 1.6 * DU, color="accent", width=style.CURVE)
    c.segment(-0.45 * DW, 1.75 * DW, color="accent", width=style.CURVE)
    c.segment(UU, V, color="muted", width=style.CONSTR, dash="dashed")
    c.segment(WW, V, color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((0, 0), UU, label="u", pos="below right")
    c.arrow((0, 0), WW, label="w", pos="left")
    c.arrow((0, 0), V, label="v = u + w", pos="above right")
    c.point((0, 0), "0", pos="below right")  # the line W runs below left
    c.label(1.6 * DU, "U", pos="right", color="accent")
    c.label(1.75 * DW, "W", pos="above", color="accent")
