"""S12, Chapter 4, fig:mov-flip-diagonal. The flip in the line y = x. (a) P(4, 1) goes to P'(1, 4) and Q(5, 3) to
Q'(3, 5); the segment PP' crosses the line at a right angle at its middle (2.5, 2.5), and R(2, 2) on the line does
not move. (b) The error: from P straight across to the left gives W(-2, 1), which is not the image.

Method: the images are computed with the formula of a flip in the line through (0, 0) and (1, 1). The code checks
them against the rule (x, y) to (y, x), that the middle of PP' is on the line, and that W is not P'.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_mov import close, flip, mirror, plane  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

P, Q, R = (4, 1), (5, 3), (2, 2)
P1, Q1 = flip(P, (0, 0), (1, 1)), flip(Q, (0, 0), (1, 1))
MID = ((P[0] + P1[0]) / 2, (P[1] + P1[1]) / 2)
W = (-2, 1)
assert close(P1, (1, 4)) and close(Q1, (3, 5)) and close(flip(R, (0, 0), (1, 1)), R)
assert close(MID, (2.5, 2.5))
assert not close(W, P1) and close(((P[0] + W[0]) / 2, (P[1] + W[1]) / 2), (1, 1))


@figure("s12-mov-flip-diagonal", size=(WIDE, 2.4), panels=2, share=True, alt="Two coordinate planes with the dashed line y = x. In the first the point P(4, 1) and its image P prime(1, 4), joined by a segment at a right angle to the line, and Q(5, 3) with its image Q prime(3, 5). In the second a wrong image W(-2, 1) found by going straight across to the left.")
def mov_flip_diagonal(a, b):
    plane(a, 0, 5, 0, 5)
    mirror(a, (-0.3, -0.3), (5.2, 5.2), "y = x", pos="above")
    for p, q, s in ((P, P1, "P"), (Q, Q1, "Q")):
        a.segment(p, q, color="ink")
        a.point(p, s, pos="right")
        a.point(q, s + "'", pos="left")
    a.right_angle(MID, P, (5, 5))
    a.point(R, "R", pos="left")
    a.caption = "the flip in $y = x$"

    plane(b, -3, 5, 0, 5, halo=("y1",), yabove=True)
    mirror(b, (-0.3, -0.3), (5.2, 5.2), "y = x", pos="above")
    b.segment(P, W, color="muted", dash="dashed")
    b.point(P, "P", pos="right")
    b.point(W, "W", pos="above", hollow=True)
    b.caption = "straight across: wrong"
