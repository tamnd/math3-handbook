"""G24, Chapter 1, fig:dan-abc: the directed angle ABC against the ordinary angle ABC.

(a) A, B, C run clockwise, and the turn from the line BA to the line BC is the ordinary angle ABC. (b) The mirror
image: A, B, C run counterclockwise, and the turn is 180 degrees minus the ordinary angle. The program asserts both
facts.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, angle_mark, dangle, orient, pt, same_mod180, turn_arrow  # noqa: E402

from mhb.figlib import figure  # noqa: E402

B = pt(0.0, 0.0)


def picture(c, A, C, clockwise, r, pos):
    assert (orient(A, B, C) < 0) == clockwise
    want = angle(A, B, C) if clockwise else 180.0 - angle(A, B, C)
    assert same_mod180(dangle(A, B, C), want)
    c.view(-0.9, 1.9, -1.35, 1.35)
    c.line(B, A, color="muted")
    c.line(B, C, color="muted")
    c.polygon([A, B, C], color="ink")
    angle_mark(c, B, A, C, r=9)
    turn_arrow(c, B, A, C, r, label=r"\measuredangle ABC", pos=pos)
    c.point(A, "A", pos=-90 if clockwise else 90)
    c.point(B, "B", pos=-150 if clockwise else 150)
    c.point(C, "C", pos=150 if clockwise else 180)


ALT = ("Two panels with a triangle ABC and the lines BA and BC drawn long. In (a) C is above the line BA, so A, B, C "
       "run clockwise; a small arc marks the angle ABC, and an arrow turns counterclockwise from BA to BC through "
       "the same angle. In (b) C is below the line BA, so A, B, C run counterclockwise; the arrow starts on BA, "
       "turns counterclockwise away from the triangle and stops on the extension of CB beyond B.")


@figure("g24-dan-abc", size=(4.6, 2.2), panels=2, alt=ALT)
def abc(a, b):
    picture(a, pt(1.5, -0.3), pt(0.5, 1.1), True, 0.42, 27)
    a.caption = "clockwise"
    picture(b, pt(1.5, 0.3), pt(0.5, -1.1), False, 0.6, "auto")
    b.caption = "counterclockwise"
