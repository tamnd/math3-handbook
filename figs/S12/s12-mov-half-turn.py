"""S12, Chapter 4, fig:mov-half-turn. The half turn about the origin takes A(2, 1), B(5, 1), C(3, 3) to A'(-2, -1),
B'(-5, -1), C'(-3, -3). Each segment from a point to its image passes through O, and O is its middle.

Method: the images are computed with the formula of a turn through 180 degrees. The code checks them against the
rule (x, y) to (-x, -y), that O is the middle of each segment, and that the triangle keeps its sides and its sense.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import area, close, draw_shape, plane, same_sides, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

T = [(2, 1), (5, 1), (3, 3)]
IM = [turn(p, (0, 0), 180) for p in T]
assert all(close(q, (-x, -y)) for q, (x, y) in zip(IM, T))
assert all(close(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), (0, 0)) for p, q in zip(T, IM))
assert same_sides(T, IM) and area(T) > 0 and area(IM) > 0


@figure("s12-mov-half-turn", size=(WIDE, 2.6), alt="A coordinate plane with the triangle A(2, 1), B(5, 1), C(3, 3) and its image under the half turn about the origin, upside down in the opposite quadrant. Dashed segments join each corner to its image through the origin.")
def mov_half_turn(c):
    plane(c, -5, 5, -3, 3, halo=("0", "x-1", "x-2"))
    for p, q in zip(T, IM):
        c.segment(p, q, color="muted", dash="dashed")
    draw_shape(c, T)
    draw_shape(c, IM, image=True)
    for p, q, s, pos, pos1 in zip(T, IM, "ABC", ("above left", "below right", "above"),
                                  ("below right", "above left", "below")):
        c.point(p, s, pos=pos)
        c.point(q, s + "'", pos=pos1)
