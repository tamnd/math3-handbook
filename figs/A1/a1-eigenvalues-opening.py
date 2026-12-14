"""A1, Chapter 8, fig:eigenvalues-opening. Two lines that do not turn under A = [[4, 1], [2, 3]].

(a) The square grid with the eigenlines through (1, 1) and (1, -2), and v1 = (1/2, 1/2), v2 = (1/2, -1), x = (1/2, 0).
(b) The image of the grid under A (the lattice of the columns (4, 2) and (1, 3)), with A v1 = 5 v1 = (5/2, 5/2),
A v2 = 2 v2 = (1, -2) on the same lines, and A x = (2, 1) off the line of x. The method: the program computes each
image as A times the vector and asserts the values of the caption.
"""

import numpy as np
from c3kit import plane
from c8kit import A, V1, V2

from mhb.figlib import FULL, figure, style

v1, v2, x = V1 / 2, V2 / 2, np.array([0.5, 0.0])
assert np.allclose(A @ v1, 5 * v1) and np.allclose(A @ v2, 2 * v2) and np.allclose(A @ x, (2, 1))
WINDOW = (-1.3, 3.2, -2.4, 3.0)
ALT = ("Two panels. Left: a square grid with two lines through the origin and three short arrows. Right: the grid "
       "after the matrix, slanted; the arrows on the two lines stretch along them, the third arrow leaves its line.")


@figure("a1-eigenvalues-opening", size=(FULL, 2.6), panels=2, alt=ALT)
def opening(a, b):
    for c, M in ((a, None), (b, A)):
        plane(c, M, r=4, window=WINDOW)
        c.line((0, 0), V1, color="accent", width=style.CTRL)
        c.line((0, 0), V2, color="accent", width=style.CTRL)
    a.arrow((0, 0), v1, label=r"\mathbf{v}_1", pos="above left", color="accent", width=style.CURVE)
    a.arrow((0, 0), v2, label=r"\mathbf{v}_2", pos="left", color="accent", width=style.CURVE)
    a.arrow((0, 0), x, label=r"\mathbf{x}", pos="below")
    b.arrow((0, 0), A @ v1, label=r"A\mathbf{v}_1 = 5\mathbf{v}_1", pos="left", color="accent", width=style.CURVE)
    b.arrow((0, 0), A @ v2, label=r"A\mathbf{v}_2 = 2\mathbf{v}_2", pos="right", color="accent", width=style.CURVE)
    b.arrow((0, 0), A @ x, label=r"A\mathbf{x}", pos="right")
    a.caption = "before"
    b.caption = r"after $A$"
