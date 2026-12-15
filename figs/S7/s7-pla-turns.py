"""S7, Chapter 1, fig:pla-turns. A pointer starts up (dashed) and turns clockwise: a quarter turn ends pointing
right, a half turn ends pointing down, a three quarter turn ends pointing left, and a full turn ends where it began.

Method: the end direction is 90 - 90 x (number of quarters) degrees; the turn arrow is an arc from the start
direction to the end direction, a little shorter at both ends so that the arrow head shows.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import arc, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

O = (0.0, 0.0)
NAMES = {1: "quarter turn", 2: "half turn", 3: "three quarter turn", 4: "full turn"}


def turn(c, quarters):
    end = 90 - 90 * quarters
    c.segment(O, polar(O, 1.1, 90), color="muted", width=1.0, dash="dashed")
    c.path(arc(O, 0.7, 90 - 6, end + 10), color="accent", width=1.2, arrow="->")
    c.arrow(O, polar(O, 1.1, end), color="ink", width=1.6)
    c.point(O, r=2.0)
    c.segment((-1.2, -1.2), (-1.2, -1.2), color="white", width=0.1)
    c.segment((1.2, 1.2), (1.2, 1.2), color="white", width=0.1)
    c.caption = NAMES[quarters]
    return end % 360


@figure("s7-pla-turns", size=(FULL, 1.55), panels=4, share=True, alt="A pointer that starts pointing up turns clockwise. After a quarter turn it points right. After a half turn it points down. After a three quarter turn it points left. After a full turn it points up again.")
def pla_turns(a, b, c, d):
    ends = []
    for k, q in zip((a, b, c, d), (1, 2, 3, 4)):
        kid(k, "normalsize")
        ends.append(turn(k, q))
    assert ends == [0, 270, 180, 90]
