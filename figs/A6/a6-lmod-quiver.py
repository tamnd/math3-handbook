"""A6, Chapter 1, fig:lmod-quiver. The quiver A2, its three indecomposable representations, and one matrix split.

Top row: the quiver 1 -> 2, then S1 = (k -> 0), P1 = (k -> k) and S2 = (0 -> k). Bottom row: the matrix
(1 0 0; 0 1 0) from k^3 to k^2, split as P1 + P1 + S1. The program finds the numbers of copies from the rank, as in
the proposition of the text: r copies of P1, dim V1 - r of S1 and dim V2 - r of S2.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[1, 0, 0], [0, 1, 0]])
R = int(np.linalg.matrix_rank(A))
V2, V1 = A.shape
COPIES = {"P_1": R, "S_1": V1 - R, "S_2": V2 - R}
assert COPIES == {"P_1": 2, "S_1": 1, "S_2": 0}
# Each basis vector e_j of k^3 with j < r goes to e_j, a copy of P1; the rest go to 0, copies of S1.
assert all((A[:, j] == np.eye(2, dtype=int)[:, j]).all() for j in range(R))
assert all((A[:, j] == 0).all() for j in range(R, V1))

ALT = ("Top row, from left to right: the quiver, two dots 1 and 2 joined by an arrow a; then three small "
       "diagrams k to 0 named S1, k to k with the arrow 1 named P1, and 0 to k named S2. Bottom row: k cubed to k "
       "squared by the matrix with rows 1 0 0 and 0 1 0, equals P1 plus P1 plus S1.")

GAP = 1.1


def rep(c, x, y, left, right, map_label, name):
    """A representation of A2 with the spaces `left` and `right`, placed with its left space at (x, y)."""
    c.label((x, y), left, pos="center")
    c.label((x + GAP, y), right, pos="center")
    c.arrow((x + 0.25, y), (x + GAP - 0.25, y), width=0.7, color="ink")
    if map_label:
        c.label((x + GAP / 2, y), map_label, pos="above", size="footnotesize")
    if name:
        c.label((x + GAP / 2, y - 0.45), name, pos="center", color="accent")


@figure("a6-lmod-quiver", size=(FULL, 1.8), alt=ALT)
def quiver(c):
    y = 1.4
    c.point((0, y), "1", pos="left", r=2.2)
    c.point((GAP, y), "2", pos="right", r=2.2)
    c.arrow((0.12, y), (GAP - 0.12, y), width=0.8, color="accent", label="a", pos="above", at=0.5)
    c.label((GAP / 2, y - 0.45), "A_2", pos="center", color="accent")
    rep(c, 2.4, y, "k", "0", "", "S_1")
    rep(c, 4.4, y, "k", "k", "1", "P_1")
    rep(c, 6.4, y, "0", "k", "", "S_2")
    y = 0.0
    c.label((0.0, y), "k^3", pos="center")
    c.label((2.0, y), "k^2", pos="center")
    c.arrow((0.3, y), (1.7, y), width=0.7, color="ink")
    c.label((1.0, y + 0.1), r"\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}", pos="above",
            size="footnotesize", box=(1.5, 0.75))
    parts = ["P_1"] * COPIES["P_1"] + ["S_1"] * COPIES["S_1"] + ["S_2"] * COPIES["S_2"]
    c.label((2.75, y), r"\cong " + r" \oplus ".join(parts), pos="right", color="accent")
