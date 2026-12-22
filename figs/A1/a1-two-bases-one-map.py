"""A1, Chapter 6, fig:two-bases-one-map. One map in two bases.

(a) In the standard basis, A = [[2, 1], [1, 2]] sends the unit square to the parallelogram on (2, 1) and (1, 2).
(b) In the basis v1 = (1, 1), v2 = (1, -1), A sends v1 to 3 v1 and v2 to v2, so the parallelogram on v1, v2 goes to
the one on 3 v1, v2. The method: the program computes A v for each vector it draws, checks A v1 = 3 v1 and A v2 = v2,
and checks that P^(-1) A P is diag(3, 1) for P with the columns v1, v2.
"""

import numpy as np
from c3kit import plane

from mhb.figlib import FULL, figure, style

A = np.array([[2, 1], [1, 2]])
V1, V2 = np.array([1, 1]), np.array([1, -1])
P = np.column_stack([V1, V2])
assert (A @ V1 == 3 * V1).all() and (A @ V2 == V2).all()
assert np.allclose(np.linalg.inv(P) @ A @ P, np.diag([3, 1]))
WINDOW = (-1.3, 4.4, -1.6, 3.5)
O = np.zeros(2)


def para(u, v):
    return [O, u, u + v, v]


ALT = ("(a) A square grid, the dashed unit square and a shaded parallelogram on arrows A e1, A e2. (b) A diagonal "
       "grid, a dashed square on v1, up and right, and v2, down and right, and a shaded rectangle on A v1 = 3 v1 "
       "and A v2 = v2. The labels give the two matrices.")


@figure("a1-two-bases-one-map", size=(FULL, 2.3), panels=2, alt=ALT)
def two_bases(a, b):
    E1, E2 = np.array([1, 0]), np.array([0, 1])
    plane(a, None, r=5, window=WINDOW)
    a.region(para(A @ E1, A @ E2), color="accent", k=0.8, edge="accent", width=style.CURVE)
    a.polygon(para(E1, E2), color="muted", width=style.CTRL, dash="dashed")
    a.arrow(O, A @ E1, label=r"A\mathbf{e}_1", pos="below right")
    a.arrow(O, A @ E2, label=r"A\mathbf{e}_2", pos="above left")
    plane(b, P, r=5, window=WINDOW)
    b.region(para(A @ V1, A @ V2), color="accent", k=0.8, edge="accent", width=style.CURVE)
    b.polygon(para(V1, V2), color="muted", width=style.CTRL, dash="dashed")
    b.arrow(O, A @ V1, label=r"A\mathbf{v}_1 = 3\mathbf{v}_1", pos="above left")
    b.arrow(O, V1, label=r"\mathbf{v}_1", pos="above left", color="muted")
    b.arrow(O, A @ V2, label=r"A\mathbf{v}_2 = \mathbf{v}_2", pos="below")
    a.caption = r"standard basis: $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$"
    b.caption = r"basis $\mathbf{v}_1, \mathbf{v}_2$: $\begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$"
