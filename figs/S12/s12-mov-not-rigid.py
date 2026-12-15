"""S12, Chapter 4, fig:mov-not-rigid. A move that is not rigid: the rule (x, y) to (2x, y) takes (a) the square
ABCD with sides 2 to (b) a rectangle with sides 4 and 2. The diagonal AC changes its length and its angle with AB.

Method: the image is computed with the rule. The code checks that AB doubles, that AD keeps its length, and that
the angle at A between AB and the diagonal changes from 45 degrees.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import dist, draw_shape  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

SQ = [(0.0, 0.0), (2.0, 0.0), (2.0, 2.0), (0.0, 2.0)]


def stretch(p):
    return (2 * p[0], p[1])


IM = [stretch(p) for p in SQ]
assert abs(dist(IM[0], IM[1]) - 2 * dist(SQ[0], SQ[1])) < 1e-9
assert abs(dist(IM[0], IM[3]) - dist(SQ[0], SQ[3])) < 1e-9
assert abs(math.degrees(math.atan2(SQ[2][1], SQ[2][0])) - 45) < 1e-9
assert abs(math.degrees(math.atan2(IM[2][1], IM[2][0])) - 45) > 15


@figure("s12-mov-not-rigid", size=(WIDE, 1.7), panels=2, share=True, ratios=(1, 1.6), alt="Two pictures on squared paper. In the first a square ABCD with sides 2 and its diagonal AC. In the second the image under the rule x to 2x: a rectangle with sides 4 and 2, with a longer and flatter diagonal.")
def mov_not_rigid(a, b):
    for c, pts, img, names in ((a, SQ, False, "ABCD"), (b, IM, True, "ABCD")):
        c.grid(0, 4 if img else 2, 0, 2, 0.5)
        draw_shape(c, pts, image=img)
        c.segment(pts[0], pts[2], color="ink", dash="dashed")
        mark = "'" if img else ""
        for p, s, pos in zip(pts, names, ("below left", "below right", "above right", "above left")):
            c.point(p, s + mark, pos=pos)
    a.caption = "the square"
    b.caption = "its image"
