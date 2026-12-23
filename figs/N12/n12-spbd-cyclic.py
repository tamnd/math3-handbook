"""N12, Chapter 3, fig:spbd-cyclic. The cyclic subspaces of diag(1, 1, 2) on C^3, drawn in R^3.

The eigenspace of the eigenvalue 1 is the plane of e_1, e_2. For x = e_1 + e_3, p(A) x = p(1) e_1 + p(2) e_3, so the
cyclic subspace of x is the plane of e_1 and e_3. Its orthogonal complement is the line of e_2, which is the second
cyclic subspace. The program checks that the Krylov matrix [x, A x, A^2 x] has rank 2 and spans the plane of e_1,
e_3, and that no vector is cyclic, since (A - 1)(A - 2) = 0.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A = np.diag([1.0, 1.0, 2.0])
X = np.array([1.0, 0.0, 1.0])
KR = np.column_stack([X, A @ X, A @ A @ X])
assert np.linalg.matrix_rank(KR) == 2
assert np.allclose(KR[1, :], 0)
assert np.allclose((A - np.eye(3)) @ (A - 2 * np.eye(3)), 0)
VIEW = (-55, 22)
ALT = ("Three axes e1, e2, e3. The plane of e1 and e2 is shaded grey and marked as the eigenspace for 1. The plane "
       "of e1 and e3 is shaded in colour, with the vector e1 + e3 in it, marked as the cyclic subspace of e1 + e3. "
       "The e2 axis is drawn thick as the second cyclic subspace.")


@figure("n12-spbd-cyclic", size=(WIDE, 2.6), view=VIEW, alt=ALT)
def cyclic(c):
    c.polygon3([(0, 0, 0), (1.2, 0, 0), (1.2, 1.2, 0), (0, 1.2, 0)], fill="muted", k=0.85, edge="muted")
    c.polygon3([(0, 0, 0), (1.2, 0, 0), (1.2, 0, 1.2), (0, 0, 1.2)], fill="accent", k=0.8, edge="accent")
    c.axes3(length=1.45, labels=("e_1", "e_2", "e_3"))
    c.segment3((0, 0, 0), (0, 1.3, 0), color="ink", width=1.6)
    c.arrow3((0, 0, 0), (1, 0, 1), color="accent", width=1.2, label="e_1 + e_3", pos="above left")
    c.label((0.95, 0.95, 0), r"\ker(A - 1)", pos="below right", color="muted", size="scriptsize")
    c.label((0.2, 0, 1.05), r"\mathcal{H}_{e_1 + e_3}", pos="right", color="accent", size="scriptsize")
