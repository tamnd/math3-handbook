"""S12, Chapter 4, fig:mov-line-to-line. Why a rigid motion takes a line to a line. (a) B is between A and C on a
line, and a turn takes A, B, C to A', B', C', again on a line. (b) The picture that cannot happen: if B' were off
the segment A'C', the path from A' through B' to C' would be longer than A'C'.

Method: the images in (a) are computed with the formula of a turn. The code checks that AB + BC = AC, that
A'B' + B'C' = A'C', and that in (b) the bent path is longer than the straight one.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import dist, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, C = (0.0, 0.0), (1.4, 0.5), (3.5, 1.25)
O, DEG = (5.0, 0.0), 60
A1, B1, C1 = (turn(p, O, DEG) for p in (A, B, C))
assert abs(dist(A, B) + dist(B, C) - dist(A, C)) < 1e-9
assert abs(dist(A1, B1) + dist(B1, C1) - dist(A1, C1)) < 1e-9

X, Y, Z = (0.0, 0.0), (1.6, 1.1), (3.6, 0.0)
assert dist(X, Y) + dist(Y, Z) > dist(X, Z) + 0.5


def ext(p, q, t):
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


@figure("s12-mov-line-to-line", size=(WIDE, 2.2), panels=2, share=False, ratios=(1.2, 1), alt="Two pictures. In the first three points A, B, C on a line and their images under a turn about O, which are again on a line. In the second a point B prime above the segment from A prime to C prime, with a bent path through it that is longer than the segment.")
def mov_line_to_line(a, b):
    a.segment(ext(A, C, -0.15), ext(A, C, 1.15), color="ink")
    a.segment(ext(A1, C1, -0.15), ext(A1, C1, 1.15), color="accent")
    for p, s, pos in ((A, "A", "above left"), (B, "B", "above left"), (C, "C", "above left")):
        a.point(p, s, pos=pos)
    for p, s in ((A1, "A'"), (B1, "B'"), (C1, "C'")):
        a.point(p, s, pos="left")
    a.point(O, "O", pos="right")
    a.caption = "the images are on a line"

    b.segment(X, Z, color="ink")
    b.path([X, Y, Z], color="accent", dash="dashed")
    b.point(X, "A'", pos="below")
    b.point(Y, "B'", pos="above")
    b.point(Z, "C'", pos="below")
    b.caption = "this cannot happen"
