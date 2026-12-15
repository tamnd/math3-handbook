"""S12, Chapter 4, fig:mov-sense. The sense of turning. The corners A, B, C of a triangle go round
counterclockwise. (a) After a turn, A', B', C' still go round counterclockwise. (b) After a flip in the dashed
line, A', B', C' go round clockwise.

Method: the images are computed with the formulas of a turn and a flip. The code checks the sense with the signed
area: positive for the start and the turn, negative for the flip, and the same sides for both images.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import area, draw_shape, flip, mirror, same_sides, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

T = [(0.0, 0.0), (2.0, 0.0), (0.6, 1.6)]
TURNED = [turn(p, (3.0, 0.4), 110) for p in T]
M0, M1 = (2.6, -0.3), (2.6, 2.0)
FLIPPED = [flip(p, M0, M1) for p in T]
assert area(T) > 0 and area(TURNED) > 0 and area(FLIPPED) < 0
assert same_sides(T, TURNED) and same_sides(T, FLIPPED)


def centre(pts):
    return (sum(x for x, _ in pts) / 3, sum(y for _, y in pts) / 3)


def sense(c, pts, ccw: bool):
    """A small circular arrow in the middle of the triangle, counterclockwise or clockwise."""
    c.arc(centre(pts), 0.28, 40, 330, color="ink", arrow="->" if ccw else "<-")


@figure("s12-mov-sense", size=(WIDE, 2.0), panels=2, share=True, alt="Two pictures. In the first a triangle ABC with a counterclockwise arrow inside and its image under a turn, also with a counterclockwise arrow. In the second the same triangle and its mirror image in a dashed line, with a clockwise arrow inside the image.")
def mov_sense(a, b):
    for c, img, ccw in ((a, TURNED, True), (b, FLIPPED, False)):
        draw_shape(c, T)
        draw_shape(c, img, image=True)
        sense(c, T, True)
        sense(c, img, ccw)
        for p, q, s in zip(T, img, "ABC"):
            c.label(p, s)
            c.label(q, s + "'")
    mirror(b, M0, M1)
    a.caption = "a turn keeps the sense"
    b.caption = "a flip changes it"
