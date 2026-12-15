"""S7, Chapter 1, fig:pla-door. A door seen from above. It turns about its hinge H. In (a) it is open a little, a
turn of 30 degrees; in (b) it is open more, a turn of 75 degrees. The dashed line is the closed door and the arrow
shows the turn. The numbers in degrees are not in the picture; Chapter 2 measures them.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_pla import arc, kid, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

H, DOOR = (0.0, 0.0), 1.6


def door(c, turn):
    c.segment((-1.0, 0), H, width=3.0)
    c.segment((DOOR + 0.1, 0), (DOOR + 1.0, 0), width=3.0)
    c.segment(H, (DOOR, 0), color="muted", width=0.8, dash="dashed")
    tip = polar(H, DOOR, turn)
    c.segment(H, tip, color="ink", width=2.2)
    c.path(arc(H, 1.15, 4, turn - 4), color="accent", width=1.2, arrow="->")
    c.point(H, r=2.2)
    c.label(H, "H", pos="below")
    c.segment((-1.0, 1.75), (-1.0, 1.75), color="white", width=0.1)
    assert tip[1] > 0.7


@figure("s7-pla-door", size=(WIDE, 1.45), panels=2, share=True, alt="A door seen from above, turning about its hinge H. In the first picture the door is open a little. In the second it is open more. An arrow shows each turn.")
def pla_door(a, b):
    kid(a)
    kid(b)
    door(a, 30)
    a.caption = "open a little"
    door(b, 75)
    b.caption = "open more"
