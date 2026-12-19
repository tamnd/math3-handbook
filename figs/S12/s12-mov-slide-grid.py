"""S12, Chapter 4, fig:mov-slide-grid. The slide by (4, -3) on the coordinate plane: the triangle A(1, 2), B(4, 2),
C(1, 4) goes to A'(5, -1), B'(8, -1), C'(5, 1). The arrow from A to A' goes 4 to the right and 3 down.

Method: each image is (x + 4, y - 3). The code checks the three images against the numbers of the text and that
the triangle keeps its sides.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import close, draw_shape, plane, same_sides, slide  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

V = (4, -3)
T = [(1, 2), (4, 2), (1, 4)]
IM = [slide(p, V) for p in T]
assert all(close(p, q) for p, q in zip(IM, [(5, -1), (8, -1), (5, 1)]))
assert same_sides(T, IM)


@figure("s12-mov-slide-grid", size=(WIDE, 2.4), alt="A coordinate plane with the triangle A(1, 2), B(4, 2), C(1, 4) and its image A prime(5, -1), B prime(8, -1), C prime(5, 1), with an arrow from A to A prime.")
def mov_slide_grid(c):
    plane(c, -1, 9, -2, 5, halo=("x4",), bare=("x5", "x7"))
    draw_shape(c, T)
    draw_shape(c, IM, image=True)
    c.arrow(T[0], IM[0], color="ink")
    for p, s, pos in zip(T, "ABC", ("below left", "below right", "above left")):
        c.point(p, s, pos=pos)
    for p, s, pos in zip(IM, "ABC", ("below left", "below right", "above right")):
        c.point(p, s + "'", pos=pos)
