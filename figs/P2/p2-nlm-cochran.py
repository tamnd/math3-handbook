"""P2, Chapter 12, fig:nlm-cochran (06-nlm-cochran.md). Cochran's split for three groups of four.

The program builds the one-way design with k = 3 groups of 4: P_0 = J/12 projects onto the line of 1 and H, block
diagonal with J_4/4, onto the group means. It checks that P_0, H - P_0 and I - H are projections that add to I_12,
with the ranks 1, 2 and 9 and the products 0. The box is a sketch: the three orthogonal edges stand for the three
pieces of a data vector, with lengths chosen for the drawing, and the program checks |y|^2 = sum of the squares.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

J = np.ones((12, 12))
P0 = J / 12
H = np.kron(np.eye(3), np.ones((4, 4)) / 4)
PIECES = [P0, H - P0, np.eye(12) - H]
assert np.allclose(sum(PIECES), np.eye(12))
assert [round(float(np.trace(P))) for P in PIECES] == [1, 2, 9]
for i, P in enumerate(PIECES):
    assert np.allclose(P @ P, P) and np.allclose(P, P.T)
    for Q in PIECES[i + 1:]:
        assert np.allclose(P @ Q, 0)

LEN = np.array([2.6, 1.7, 1.3])
Y = LEN.copy()
assert abs(Y @ Y - (LEN ** 2).sum()) < 1e-12
E = np.eye(3)
ALT = ("A rectangular box drawn in space. From one corner, three arrows along the edges stand for P_0 y, (H - P_0) y "
       "and (I - H) y, in subspaces of dimension 1, 2 and 9. The diagonal of the box from the same corner is the data "
       "vector y, so its squared length is the sum of the three squared lengths.")


@figure("p2-nlm-cochran", size=(FULL, 2.4), view=(-50, 22), alt=ALT)
def cochran(c):
    O = np.zeros(3)
    corners = [np.array([i, j, k]) * LEN for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    for p in corners:
        for q in corners:
            if (np.abs(p - q) > 1e-9).sum() == 1 and tuple(p) < tuple(q) and not np.allclose(p, O):
                c.segment3(p, q, color="muted", width=style.CONSTR, dash="dashed")
    names = [r"P_0\mathbf{y}", r"(H - P_0)\mathbf{y}", r"(I - H)\mathbf{y}"]
    dims = [r"\dim 1", r"\dim 2", r"\dim 9"]
    poss = ["below", "below", "left"]
    for i in range(3):
        c.arrow3(O, LEN[i] * E[i], color=f"series{i + 1}", label=None if i == 1 else names[i], pos=poss[i])
        c.label(LEN[i] * E[i] * 0.5, dims[i], pos=["above", "above left", "right"][i], size="footnotesize",
                color=f"series{i + 1}")
    c.label(np.array([0.9, LEN[1], 0]), names[1], pos="below left", color="series2")
    c.arrow3(O, Y, color="ink", width=style.CURVE, label=r"\mathbf{y}", pos="above")
