"""A6, Chapter 2, fig:exsq-triangle. The triangle as a complex of free Z-modules, with its boundary matrices.

The vertices v0, v1, v2, the edges e01, e02, e12 (each from the smaller to the larger index) and the face f. The
boundary d1 sends e_ij to v_j - v_i, and d2 sends f to e12 - e02 + e01. The program checks d1 d2 = 0 and computes the
homology from the ranks: H0 = Z (d1 has rank 2 and Smith form diag(1, 1, 0)), H1 = 0 and H2 = 0.
"""

import numpy as np

from mhb.figlib import figure

D1 = np.array([[-1, -1, 0], [1, 0, -1], [0, 1, 1]])      # rows v0, v1, v2; columns e01, e02, e12
D2 = np.array([[1], [-1], [1]])                           # rows e01, e02, e12
assert (D1 @ D2 == 0).all()
r1, r2 = np.linalg.matrix_rank(D1), np.linalg.matrix_rank(D2)
assert (r1, r2) == (2, 1)
assert 3 - r1 == 1                       # H0 = Z^3 / im d1 has rank 1; the minors of d1 have gcd 1, so no torsion
assert (3 - r1) - r2 == 0                # H1 = ker d1 / im d2: rank 0, and the Smith form of d2 is (1)
assert 1 - r2 == 0                       # H2 = ker d2 = 0

ALT = ("Left: a triangle with corners v0 at lower left, v1 at lower right and v2 at the top, tinted inside, with "
       "the face f and a round arrow inside. Arrows along the sides: e01 from v0 to v1, e02 from v0 to v2, e12 from "
       "v1 to v2. Right: side by side, the matrix d1 with rows v0, v1, v2 and columns e01, e02, e12, entries minus 1, minus 1, 0; "
       "1, 0, minus 1; 0, 1, 1. Then the matrix d2 with rows e01, e02, e12 and entries 1, minus 1, 1.")

V = {0: (0.0, 0.0), 1: (2.0, 0.0), 2: (1.0, 1.6)}
D1_TEX = (r"d_1 = \begin{array}{c|ccc} & e_{01} & e_{02} & e_{12} \\ \hline v_0 & -1 & -1 & 0 \\ "
          r"v_1 & 1 & 0 & -1 \\ v_2 & 0 & 1 & 1 \end{array}")
D2_TEX = r"d_2 = \begin{array}{c|c} & f \\ \hline e_{01} & 1 \\ e_{02} & -1 \\ e_{12} & 1 \end{array}"


@figure("a6-exsq-triangle", size=(5.3, 1.9), panels=2, share=False, ratios=(1.0, 1.6), alt=ALT)
def triangle(left, right):
    left.region([V[0], V[1], V[2]], color="accent")
    for (i, j), lab, pos in (((0, 1), "e_{01}", "below"), ((0, 2), "e_{02}", "above left"),
                             ((1, 2), "e_{12}", "above right")):
        p, q = np.array(V[i]), np.array(V[j])
        left.arrow(tuple(p + 0.1 * (q - p)), tuple(q - 0.1 * (q - p)), width=0.7, label=lab, pos=pos, at=0.5)
    for k, pos in ((0, "below left"), (1, "below right"), (2, "above")):
        left.point(V[k], f"v_{k}", pos=pos, r=2.0)
    left.arc((1.0, 0.55), 0.25, 20, 320, color="accent", width=0.6, arrow="->")
    left.label((1.0, 0.55), "f", pos="center", color="accent", size="footnotesize")
    right.label((0, 0), D1_TEX + r" \qquad " + D2_TEX, pos="right", size="footnotesize", box=(3.2, 0.9))
