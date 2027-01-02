"""C24, Chapter 2, fig:ctrb-decomposition. The decomposition into a controllable part and the rest, as a diagram.

In the coordinates z = S^{-1} x the system reads z_1' = A_11 z_1 + A_12 z_2 + B_1 u and z_2' = A_22 z_2. The input
enters the upper box only, and the lower box feeds the upper one. The program checks the decomposition of the tanks
example (Example ex:ctrb-tanks-hautus): with S = [e_2, e_1 + e_3, e_1 - e_3] it gives A_11 = [[-2, 2], [1, -1]],
A_12 = 0, A_22 = -1 and B_1 = (1, 0), and the lower block of S^{-1} A S and of S^{-1} b vanishes.
"""

import numpy as np

from mhb.figlib import figure

A = np.array([[-1.0, 1, 0], [1, -2, 1], [0, 1, -1]])
b = np.array([0.0, 1, 0])
S = np.array([[0.0, 1, 1], [1, 0, 0], [0, 1, -1]])
At, bt = np.linalg.solve(S, A @ S), np.linalg.solve(S, b)
assert np.allclose(At, [[-2, 2, 0], [1, -1, 0], [0, 0, -1]]) and np.allclose(bt, [1, 0, 0])
assert np.allclose(sorted(np.linalg.eigvals(At[:2, :2]).real), [-3, 0])
X0, X1, Y1, Y2 = 0.0, 4.0, (0.4, 1.4), (-1.4, -0.4)
assert Y2[1] < Y1[0]

ALT = ("A diagram with two boxes, one above the other. The upper box holds the equation z_1' = A_11 z_1 + A_12 z_2 + "
       "B_1 u, and an arrow marked u enters it from the left. The lower box holds z_2' = A_22 z_2, and no arrow "
       "enters it. An arrow marked A_12 goes up from the lower box to the upper box. Arrows marked z_1 and z_2 leave "
       "the boxes to the right.")


@figure("c24-ctrb-decomposition", size=(4.0, 1.9), aspect="equal", alt=ALT)
def decomposition(a):
    a.view(-1.4, 5.3, -1.6, 1.6)
    for (y0, y1), tex in ((Y1, r"z_1' = A_{11} z_1 + A_{12} z_2 + B_1 u"), (Y2, r"z_2' = A_{22} z_2")):
        a.rounded_rect(X0, y0, X1, y1, 0.12, color="ink")
        a.label(((X0 + X1) / 2, (y0 + y1) / 2), tex, pos="center")
    a.arrow((-1.2, 0.9), (X0, 0.9), label="u", pos="above", at=0.4, color="accent")
    a.arrow((2.0, Y2[1]), (2.0, Y1[0]), label="A_{12}", pos="right", at=0.5)
    a.arrow((X1, 0.9), (5.0, 0.9), label="z_1", pos="above", at=0.6)
    a.arrow((X1, -0.9), (5.0, -0.9), label="z_2", pos="above", at=0.6)
