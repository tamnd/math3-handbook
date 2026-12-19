"""A1, Chapter 5, fig:row-column-rank. The four subspaces of A = [[1, 2], [3, 6]], of rank 1.

(a) In the input plane R^2: the row space, the line of (1, 2), and the null space, the line of (-2, 1).
(b) In the output plane R^2: the column space, the line of (1, 3), and the left null space, the line of (-3, 1).
Each pair meets at a right angle. The method: the program checks A (-2, 1) = 0, (-3, 1) A = 0, the rank 1 and the
two dot products.
"""

import numpy as np

from mhb.figlib import FULL, figure, style
from mhb.figlib.geom import unit

A = np.array([[1, 2], [3, 6]])
ROW, NUL = np.array([1, 2]), np.array([-2, 1])
COL, LEFT = np.array([1, 3]), np.array([-3, 1])
assert np.linalg.matrix_rank(A) == 1
assert np.all(A @ NUL == 0) and np.all(LEFT @ A == 0)
assert ROW @ NUL == 0 and COL @ LEFT == 0
assert np.all(A[1] == 3 * A[0]) and np.all(A[:, 1] == 2 * A[:, 0])
O = np.zeros(2)
R = 3.2

ALT = ("Two panels, each a plane with two lines through the origin at a right angle. Left: the row space, the line "
       "through (1, 2), and the null space, the line through (-2, 1). Right: the column space, the line through "
       "(1, 3), and the left null space, the line through (-3, 1).")


def pair(c, first, second, n1, n2):
    c.view(-3.5, 3.5, -3.5, 3.5)
    c.segment((-3.4, 0), (3.4, 0), color="muted", width=style.AXIS)
    c.segment((0, -3.4), (0, 3.4), color="muted", width=style.AXIS)
    d1, d2 = unit(first), unit(second)
    c.segment(-R * d1, R * d1, color="accent", width=style.CURVE)
    c.segment(-R * d2, R * d2, color="ink", width=style.VECTOR, dash="dashed")
    c.arrow(O, first, color="accent", width=style.CURVE)
    c.arrow(O, second, color="ink", width=style.VECTOR)
    c.right_angle(O, d1, d2)
    c.label(-R * d1, n1, pos="left", color="accent")
    c.label(R * d2, n2, pos="above")
    c.label(first, f"({first[0]}, {first[1]})", pos="right", size="footnotesize")
    c.label(second, f"({second[0]}, {second[1]})", pos="below left", size="footnotesize")


@figure("a1-row-column-rank", size=(FULL, 2.5), panels=2, alt=ALT)
def four(a, b):
    pair(a, ROW, NUL, r"C(A^{\mathsf T})", "N(A)")
    pair(b, COL, LEFT, "C(A)", r"N(A^{\mathsf T})")
    a.caption = r"input plane $\mathbb{R}^2$"
    b.caption = r"output plane $\mathbb{R}^2$"
