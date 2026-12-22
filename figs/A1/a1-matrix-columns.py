"""A1, Chapter 6, fig:matrix-columns. The matrix of T(x, y, z) = (x + 2y, -x + 3z) from R^3 to R^2.

(a) The standard basis e1, e2, e3 of the domain. (b) Their images T e1 = (1, -1), T e2 = (2, 0), T e3 = (0, 3).
(c) The images are the columns of the matrix. The method: the program applies the formula of T to each basis vector,
places the images as columns, and checks that this matrix times (x, y, z) gives T(x, y, z) for a few vectors.
"""

import numpy as np
from c3kit import cells

from mhb.figlib import FULL, figure


def T(x, y, z):
    return np.array([x + 2 * y, -x + 3 * z])


E = np.eye(3)
IMAGES = [T(*e) for e in E]
M = np.column_stack(IMAGES)
assert M.tolist() == [[1, 2, 0], [-1, 0, 3]]
for v in ((1, 2, 3), (-2, 0.5, 4), (0, -1, 1)):
    assert np.allclose(M @ np.array(v), T(*v))
NAMES = [r"\mathbf{e}_1", r"\mathbf{e}_2", r"\mathbf{e}_3"]


ALT = ("(a) Axes x, y, z with arrows e1, e2, e3 along them. (b) Plane axes with arrows T e1, down and to the right, "
       "T e2, along the horizontal axis, and T e3, straight up. (c) A shaded matrix with rows 1 2 0 and minus 1 0 "
       "3, its columns labelled T e1, T e2, T e3.")


@figure("a1-matrix-columns", size=(FULL, 1.9), panels=3, view=(-55, 18), share=False, ratios=(1, 1.1, 0.9), alt=ALT)
def matrix_columns(a, b, c):
    a.axes3(length=1.5, labels=("x", "y", "z"))
    for e, name, where in zip(E, NAMES, ("below", "below right", "left"), strict=True):
        a.arrow3((0, 0, 0), e, label=name, pos=where, color="accent")
    b.view(-1.6, 2.8, -1.6, 3.4)
    b.segment((-1.4, 0), (2.6, 0), color="muted", width=0.5)
    b.segment((0, -1.4), (0, 3.2), color="muted", width=0.5)
    for img, name, where in zip(IMAGES, NAMES, ("below left", "below", "right"), strict=True):
        b.arrow((0, 0), img, label=rf"T{name}", pos=where, color="accent")
    cells(c, M.astype(int).tolist(), at=(0, 0), tinted={(i, j) for i in range(2) for j in range(3)})
    for j, name in enumerate(NAMES):
        c.label((j + 0.5, -2), rf"T{name}", pos="below", size="footnotesize")
    a.caption = r"the basis of $\mathbb{R}^3$"
    b.caption = r"the images in $\mathbb{R}^2$"
    c.caption = "the matrix"
