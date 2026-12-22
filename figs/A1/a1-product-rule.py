"""A1, Chapter 7, fig:product-rule. Area factors multiply: det(AB) = det A det B.

B = [[1, 0.5], [0, 2]] (det 2) and A = [[1.5, 0], [0.5, 1]] (det 1.5). (a) The unit square. (b) Its image under B.
(c) The image of (b) under A, which is the image of the square under AB = [[1.5, 0.75], [0.5, 2.25]], det 3. The
method: the program computes AB, the three determinants, and the area of each drawn parallelogram by the shoelace
formula, and checks 1, 2 and 3.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

B = np.array([[1, 0.5], [0, 2]])
A = np.array([[1.5, 0], [0.5, 1]])
AB = A @ B
assert np.allclose(AB, [[1.5, 0.75], [0.5, 2.25]])
assert np.isclose(np.linalg.det(B), 2) and np.isclose(np.linalg.det(A), 1.5) and np.isclose(np.linalg.det(AB), 3)
SQUARE = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
SHAPES = [SQUARE, SQUARE @ B.T, SQUARE @ AB.T]


def shoelace(P):
    return 0.5 * sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))


assert [round(shoelace(P), 12) for P in SHAPES] == [1, 2, 3]


ALT = ("Three grids from the origin. (a) The shaded unit square, marked 1. (b) A parallelogram leaning right, base "
       "1 and height 2, marked 2. (c) A larger slanted parallelogram, marked 3.")


@figure("a1-product-rule", size=(FULL, 1.95), panels=3, alt=ALT)
def product(*cs):
    for c, P, area in zip(cs, SHAPES, (1, 2, 3), strict=True):
        c.view(-0.4, 2.6, -0.4, 3.0)
        c.grid(-0.4, 2.6, -0.4, 3.0, step=0.5)
        c.segment((-0.4, 0), (2.6, 0), color="muted", width=style.AXIS)
        c.segment((0, -0.4), (0, 3.0), color="muted", width=style.AXIS)
        c.region([tuple(p) for p in P], color="accent", k=0.78, edge="ink", width=style.CTRL)
        c.label(tuple(P.mean(axis=0)), str(area), pos="center")
    cs[0].caption = "area 1"
    cs[1].caption = r"$B$: area $2$"
    cs[2].caption = r"$AB$: area $1.5 \cdot 2 = 3$"
