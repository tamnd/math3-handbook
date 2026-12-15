"""S12, Chapter 4, fig:mov-tracing. A move of the whole page with tracing paper: (a) a triangle ABC and a point P
outside it, traced on a sheet held by a pin at O; (b) the sheet turned about the pin through 60 degrees, which
carries every point of the trace, also P, to its image.

Method: the images are the turn of each point about O, computed with the formula of a turn. The code checks that
the turn keeps the distance of every two of the five points, and that O does not move.
"""

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import close, dist, draw_shape, turn  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = (3.0, 1.6)
A, B, C, P = (0.6, 0.3), (2.8, 0.5), (1.2, 2.2), (3.9, 2.6)
SHEET = [(-0.3, -0.3), (4.5, -0.3), (4.5, 3.2), (-0.3, 3.2)]
DEG = 60


def t(p):
    return turn(p, O, DEG)


ANG = math.degrees(math.atan2(P[1] - O[1], P[0] - O[0]))
PTS = [O, A, B, C, P]
for p, q in combinations(PTS, 2):
    assert abs(dist(p, q) - dist(t(p), t(q))) < 1e-9
assert close(t(O), O)


@figure("s12-mov-tracing", size=(WIDE, 2.2), panels=2, share=True, alt="Two pictures. In the first a triangle ABC and a point P are traced on a sheet of tracing paper held by a pin at O. In the second the sheet is turned about the pin, and the triangle and the point have moved to A prime B prime C prime and P prime.")
def mov_tracing(a, b):
    a.polygon(SHEET, color="muted", dash="dashed", width=0.6)
    draw_shape(a, [A, B, C])
    for p, s, pos in ((A, "A", "below left"), (B, "B", "below right"), (C, "C", "above"), (P, "P", "right")):
        a.point(p, s, pos=pos)
    a.point(O, "O", pos="below")
    a.caption = "the trace on the page"

    b.polygon(SHEET, color="light", width=0.6)
    b.polygon([t(p) for p in SHEET], color="muted", dash="dashed", width=0.6)
    draw_shape(b, [A, B, C])
    draw_shape(b, [t(A), t(B), t(C)], image=True)
    for p, s, pos in ((A, "A'", "below"), (B, "B'", "right"), (C, "C'", "below"), (P, "P'", "above")):
        b.point(t(p), s, pos=pos)
    b.point(P, "P", pos="below right")
    b.arc(O, dist(O, P), ANG, ANG + DEG, color="muted", arrow="->")
    b.point(O, "O", pos="below")
    b.caption = "the trace turned about the pin"
