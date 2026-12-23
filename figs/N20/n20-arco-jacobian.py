"""N20, Chapter 3, fig:arco-jacobian. The unit square and its image under a linear map into space.

The matrix has the columns (1, 0, 1) and (0, 2, 1). Its Gram determinant is 2 * 5 - 1 = 9 and its minors are 2, 1 and -2, so
the area of the parallelogram is 3. The projection onto the plane of the first two coordinates has the area 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

L = np.array([[1, 0], [0, 2], [1, 1]])
gram = round(np.linalg.det(L.T @ L))
minors = [round(np.linalg.det(L[[i, j]])) for i, j in ((0, 1), (0, 2), (1, 2))]
assert gram == 9 and minors == [2, 1, -2] and sum(m * m for m in minors) == gram
assert math.isclose(np.linalg.norm(np.cross(L[:, 0], L[:, 1])), 3)
ALT = ("Two panels. (a) The unit square with the unit vectors e1 and e2 along two sides. (b) A parallelogram in space, spanned "
       "by the vectors L e1 and L e2 from the origin and marked with the area 3. Under it, on the floor, is its projection, a "
       "grey rectangle of the area 2. Dashed vertical lines join the corners.")


@figure("n20-arco-jacobian", size=(FULL * 0.95, 2.5), panels=2, share=False, ratios=(2, 3), view=(-112, 24), alt=ALT)
def draw(one, two):
    one.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", k=0.7, edge="ink")
    one.arrow((0, 0), (1, 0), width=1.2)
    one.arrow((0, 0), (0, 1), width=1.2)
    one.label((0.5, 0), "e_1", pos="below", gap=4)
    one.label((0, 0.5), "e_2", pos="left", gap=4)
    one.label((0.5, 0.5), "1", pos="center")
    one.path([(-0.45, -0.3), (1.45, -0.3)], color=None)
    o, a, b = np.zeros(3), L[:, 0].astype(float), L[:, 1].astype(float)
    floor = [p * (1, 1, 0) for p in (o, a, a + b, b)]
    two.polygon3(floor, fill="ink", k=0.82, opacity=1.0, edge="muted", width=0.6)
    two.polygon3([o, a, a + b, b], fill="accent", k=0.6, opacity=0.8, edge="ink", width=0.8)
    for p in (a, b, a + b):
        two.segment3(p * (1, 1, 0), p, color="muted", width=0.6, dash="dashed")
    two.path([o, a], width=1.2, arrow="->")
    two.path([o, b], width=1.2, arrow="->")
    two.label(a / 2, "L e_1", pos="below right", gap=4)
    two.label(b / 2, "L e_2", pos="above left", gap=4)
    two.label((a + b) / 2 + (0, 0, 0.1), "3", pos="center")
    two.label((0.0, 1.55, 0), "2", pos="below left", gap=4, color="muted")
