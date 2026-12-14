"""A1, Chapter 10, fig:row-null-orthogonal. The row space and the null space of A meet at a right angle.

The method: A has the rows r1 = (1, 0, -1) and r2 = (1, 1, 1). The program finds N(A) from the cross product,
x = r1 x r2 = (1, -2, 1), checks A x = 0, and checks that x is orthogonal to every combination s r1 + t r2 on a grid,
so that the line N(A) stands at a right angle on the plane C(A^T). The picture is drawn after the rotation
frame(r1, r2), which lays the row space flat.
"""

import numpy as np
from c10kit import frame, patch, right_angle3

from mhb.figlib import WIDE, figure

R1, R2 = np.array([1, 0, -1]), np.array([1, 1, 1])
A = np.array([R1, R2])
X = np.cross(R1, R2)
assert np.array_equal(X, (1, -2, 1)) and not np.any(A @ X)
for s in range(-3, 4):
    for t in range(-3, 4):
        assert (s * R1 + t * R2) @ X == 0
O = np.zeros(3)
F = frame(R1, R2)
PATCH = patch(R1, R2, O + 0.3 * R2, half=(2.2, 1.9))
XS = X / np.linalg.norm(X) * 1.9                       # x drawn shorter so that it fits
VIEW = (-60, 22)
ALT = ("A horizontal plane, the row space of A, holding the two rows r1 = (1, 0, -1) and r2 = (1, 1, 1) as arrows. "
       "A line, the null space N(A), stands on the plane at a right angle, with the arrow x = (1, -2, 1) along it.")


@figure("a1-row-null-orthogonal", size=(WIDE, 2.6), view=VIEW, alt=ALT)
def row_null(c):
    c.polygon3([F(q) for q in PATCH], k=0.88, edge="muted")
    c.label(F(PATCH[1]), r"C(A^{\mathsf T})", pos="right", color="accent")
    c.segment3(F(-0.5 * XS), F(1.35 * XS), color="muted", width=0.5)
    c.label(F(1.35 * XS), "N(A)", pos="above", color="muted")
    c.arrow3(F(O), F(R1), label=r"\mathbf{r}_1", pos="below")
    c.arrow3(F(O), F(R2), label=r"\mathbf{r}_2", pos="right")
    c.arrow3(F(O), F(XS), color="accent", width=1.2, label=r"\mathbf{x} = (1, -2, 1)", pos="right")
    right_angle3(c, F(O), F(XS), F(R1), s=0.22)
    right_angle3(c, F(O), F(XS), F(R2), s=0.22)
    c.point(F(O), "0", pos="below left")
