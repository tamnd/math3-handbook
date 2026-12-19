"""A1, Chapter 11, fig:least-squares-opening. A system A x = b with no solution: b is off the column space, and the
least squares solution sends A x to the foot p of the perpendicular from b.

The method: the columns of A are a1 = (1, 1, 0) and a2 = (0, 1, 1), the plane of Chapter 4, and b = (1, 0, 0). The
program checks that b is not in C(A), solves the normal equations A^T A x = A^T b, finds x = (2/3, -1/3),
p = (2/3, 1/3, -1/3) and the residual r = b - p = (1/3, -1/3, 1/3), checks that r is orthogonal to both columns, and
checks that no other point of the patch of C(A) is nearer to b.
"""

import numpy as np
from c10kit import frame, patch, right_angle3

from mhb.figlib import WIDE, figure

A1, A2 = np.array([1, 1, 0]), np.array([0, 1, 1])
B = np.array([1, 0, 0])
A = np.column_stack([A1, A2])
assert np.linalg.matrix_rank(np.column_stack([A, B])) == 3          # b is not in C(A)
X = np.linalg.solve(A.T @ A, A.T @ B)
P = A @ X
R = B - P
assert np.allclose(X, (2 / 3, -1 / 3)) and np.allclose(P, (2 / 3, 1 / 3, -1 / 3)) and np.allclose(R, np.ones(3) / 3 * (1, -1, 1))
assert abs(R @ A1) < 1e-12 and abs(R @ A2) < 1e-12
O = np.zeros(3)
PATCH = patch(A1, A2, (A1 + A2) * 0.22, half=(1.25, 1.05))
for s in np.linspace(-1, 1, 9):
    for t in np.linspace(-1, 1, 9):
        w = P + s * A1 + t * A2
        assert np.linalg.norm(B - w) >= np.linalg.norm(R) - 1e-12
F = frame(A1, A2)
VIEW = (-75, 20)
ALT = ("A tilted plane through the origin, the column space of A, with the two columns a1 and a2 drawn in it. The "
       "arrow b leaves the origin and ends above the plane. The point p = A x-hat lies in the plane under b, and the "
       "short residual r goes from p up to b at a right angle to the plane.")


@figure("a1-least-squares-opening", size=(WIDE, 2.6), view=VIEW, alt=ALT)
def opening(c):
    c.polygon3([F(q) for q in PATCH], k=0.88, edge="muted")
    c.label(F(PATCH[2]), "C(A)", pos="right", color="accent")
    c.arrow3(F(O), F(A1), color="muted", label=r"\mathbf{a}_1", pos="below")
    c.arrow3(F(O), F(A2), color="muted", label=r"\mathbf{a}_2", pos="below right")
    c.arrow3(F(O), F(P), color="accent", width=1.2, label=r"\mathbf{p} = A\hat{\mathbf{x}}", pos="below right")
    c.arrow3(F(O), F(B))
    c.label(F(B), r"\mathbf{b}", pos="above", halo=True)  # on the far edge of the plane
    c.segment3(F(P), F(B), color="accent", width=1.2, dash="densely dashed")
    c.label(F((P + B) / 2), r"\mathbf{r}", pos="right", color="accent")
    right_angle3(c, F(P), F(R) - F(O), F(O) - F(P), s=0.1)
    c.point(F(O), "0", pos="below left")
