"""S12, Chapter 4, fig:mov-flip-axes. The flips in the axes: (a) the flip in the x-axis takes the triangle
A(1, 1), B(4, 2), C(2, 4) to A'(1, -1), B'(4, -2), C'(2, -4); (b) the flip in the y-axis takes it to A'(-1, 1),
B'(-4, 2), C'(-2, 4).

Method: the images are computed with the formula of a flip in each axis. The code checks them against the rules
(x, y) to (x, -y) and (x, y) to (-x, y), that both keep the sides, and that both change the sense of the corners.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import area, close, draw_shape, flip, plane, same_sides  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

T = [(1, 1), (4, 2), (2, 4)]
FX = [flip(p, (0, 0), (1, 0)) for p in T]
FY = [flip(p, (0, 0), (0, 1)) for p in T]
assert all(close(p, (x, -y)) for p, (x, y) in zip(FX, T))
assert all(close(p, (-x, y)) for p, (x, y) in zip(FY, T))
assert same_sides(T, FX) and same_sides(T, FY)
assert area(T) > 0 and area(FX) < 0 and area(FY) < 0

POS = ("below right", "right", "above")


@figure("s12-mov-flip-axes", size=(WIDE, 2.8), panels=2, share=True, alt="Two coordinate planes. In the first a triangle ABC above the x-axis and its mirror image below the x-axis. In the second the same triangle and its mirror image to the left of the y-axis.")
def mov_flip_axes(a, b):
    plane(a, 0, 5, -5, 5)
    draw_shape(a, T)
    draw_shape(a, FX, image=True)
    for p, q, s, pos in zip(T, FX, "ABC", ("above left", "right", "above")):
        a.point(p, s, pos=pos)
        if s == "A":
            # no clear place for A' between the y-axis and the side A'C': a halo where it meets the y-axis
            a.point(q)
            a.label(q, "A'", pos="below left", halo=True)
        else:
            a.point(q, s + "'", pos=pos.replace("above", "below"))
    a.caption = "the flip in the $x$-axis"

    plane(b, -5, 5, 0, 5, yabove=True)
    draw_shape(b, T)
    draw_shape(b, FY, image=True)
    # A and A' stand out from the y-axis and a little down, under the sides AB and A'B' and clear of the x-axis
    for p, q, s, pos in zip(T, FY, "ABC", (330,) + POS[1:]):
        b.point(p, s, pos=pos)
        b.point(q, s + "'", pos=210 if s == "A" else pos.replace("right", "left"))
    b.caption = "the flip in the $y$-axis"
