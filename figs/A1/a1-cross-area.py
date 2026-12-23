"""A1, Chapter 1, fig:cross-area.

u x v is perpendicular to u and v, and its length is the area of their parallelogram: here (0,0,3) and area 3.

The method: u x v = (0, 0, 3) is computed from the formula; its length is the area 3 of the parallelogram on
u = (2, 0, 0) and v = (1, 1.5, 0), base 2 times height 1.5.
"""

import numpy as np

from mhb.figlib import figure

U, V = np.array([2, 0, 0]), np.array([1, 1.5, 0])
W = np.cross(U, V)
assert tuple(W) == (0, 0, 3) and U @ W == 0 and V @ W == 0
assert np.linalg.norm(W) == 2 * 1.5 == 3
O = np.zeros(3)


ALT = ("Axes x, y, z. Arrows u along the x axis and v in the floor span a shaded parallelogram marked area 3. The "
       "arrow u cross v = (0, 0, 3) rises along the z axis, with a right-angle mark at its foot.")


@figure("a1-cross-area", size=(2.7, 2.6), view=(-55, 32), alt=ALT)
def cross_area(c):
    c.axes3((3.4, 2.6, 3.6))
    c.polygon3([O, U, U + V, V], k=0.85, opacity=0.85, edge="accent")
    c.label((U + V) / 2, r"\text{area } 3", pos="center", color="accent")
    c.arrow3(O, U, label=r"\mathbf{u}", pos="below")
    c.arrow3(O, V, label=r"\mathbf{v}", pos="below right")
    s = 0.3                                   # the mark of the right angle between u x v and u
    c.path([s * W / 3, s * W / 3 + s * U / 2, s * U / 2], width=0.5)
    c.arrow3(O, W, color="accent", width=1.2, label=r"\mathbf{u}\times\mathbf{v} = (0,0,3)", pos="right")
