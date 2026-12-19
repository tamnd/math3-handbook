"""A1, Chapter 10, fig:orthogonality-opening. A vector b, its projection p on a plane W, and the error e = b - p at a
right angle to W.

The method: W is spanned by a1 = (1, 1, 0) and a2 = (0, 1, 1), and b = (2, 2, 3). The program solves the normal
equations A^T A x = A^T b, finds x = (1, 2) and p = a1 + 2 a2 = (1, 3, 2), and checks that e = b - p = (1, -1, 1) is
orthogonal to a1 and a2. Then it checks the best approximation: every other point w of the patch of W is farther from b.
"""

import numpy as np
from c10kit import frame, patch, right_angle3

from mhb.figlib import WIDE, figure

A1, A2 = np.array([1, 1, 0]), np.array([0, 1, 1])
B = np.array([2, 2, 3])
A = np.column_stack([A1, A2])
X = np.linalg.solve(A.T @ A, A.T @ B)
P = A @ X
E = B - P
assert np.allclose(X, (1, 2)) and np.allclose(P, (1, 3, 2)) and np.allclose(E, (1, -1, 1))
assert abs(E @ A1) < 1e-12 and abs(E @ A2) < 1e-12
O = np.zeros(3)
PATCH = patch(A1, A2, P * 0.5, half=(2.2, 1.6))
for s in np.linspace(-1, 1, 5):              # every other point of W is farther from b
    for t in np.linspace(-1, 1, 5):
        w = P + s * A1 + t * A2
        assert np.linalg.norm(B - w) >= np.linalg.norm(E) - 1e-12
F = frame(A1, A2)                              # lay W flat; a rotation keeps the right angle
VIEW = (-70, 24)
ALT = ("A tilted plane W through the origin. An arrow b leaves the origin and ends above the plane. Its shadow p "
       "lies in the plane, and the short error e goes from the tip of p up to the tip of b at a right angle.")


@figure("a1-orthogonality-opening", size=(WIDE, 2.7), view=VIEW, alt=ALT)
def opening(c):
    c.polygon3([F(q) for q in PATCH], k=0.88, edge="muted")
    c.label(F(PATCH[1]), "W", pos="right", color="accent")
    c.arrow3(F(O), F(A1), color="muted", label=r"\mathbf{a}_1", pos="above")
    c.arrow3(F(O), F(A2), color="muted", label=r"\mathbf{a}_2", pos="above")
    c.arrow3(F(O), F(P), color="accent", width=1.2, label=r"\mathbf{p}", pos="below right")
    c.arrow3(F(O), F(B), label=r"\mathbf{b}", pos="above left")
    c.segment3(F(P), F(B), color="accent", width=1.2, dash="densely dashed")
    c.label(F((P + B) / 2), r"\mathbf{e}", pos="right", color="accent")
    right_angle3(c, F(P), F(E) - F(O), F(O) - F(P))
    c.point(F(O), "0", pos="above left")
