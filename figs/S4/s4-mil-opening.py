"""S4, Chapter 1, fig:s4-mil-opening. The opening story: Ben holds a box of a thousand small cubes, a cube 10 cm on
each side. Kim has drawn, on the floor of the hall, a box 1 m on each side, and Lan stands next to it. Can a million
small cubes fit in the big box?

Method: one unit of the canvas is 0.5 m, so the big box is 2 units on each side and the thousand box 0.2 units. The
code checks that the big box is 10 times the small box along each edge, so that it holds 10 x 10 x 10 = 1000
thousand boxes, which is a million small cubes; Lan is drawn 1.3 m tall to show the size.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import box, child  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

UNIT = 2.0          # canvas units in 1 m
SMALL = 0.1         # the thousand box: 10 cm
BIG = 1.0           # the drawn box: 1 m
assert round(BIG / SMALL) == 10 and round((BIG / SMALL) ** 3) * 1000 == 1_000_000
LAN = 1.3
S = LAN * UNIT / 1.17       # child() is 1.17 s tall


@figure("s4-mil-opening", size=(FULL, 2.9), alt="Ben holds a small box of a thousand cubes, 10 cm on each side. Next to him is a big box, 1 m on each side, with Lan standing beside it. Kim stands next to Lan. The words over the big box ask: a million?")
def opening(c):
    kid(c)
    c.segment((-1.2, 0), (10.0, 0), color="muted", width=0.6)
    child(c, 0.0, 0.0, "Ben", s=S * 0.95)
    box(c, 0.6, 1.0, SMALL * UNIT, SMALL * UNIT, SMALL * UNIT, cells=(10, 10, 10), u=SMALL * UNIT / 10)
    c.text((0.85, 1.5), "$1000$", pos="center", size="normalsize")
    x0 = 2.6
    w = BIG * UNIT
    box(c, x0, 0.0, w, w, w, fill="white")
    c.text((x0 + w / 2, -0.32), "1 m", pos="center", size="normalsize")
    c.text((x0 + w + 0.5 * w + 0.45, 0.5 * 0.32 * w + w / 2), "1 m", pos="center", size="normalsize")
    c.text((x0 + w / 2 + 0.5, w + 0.32 * w + 0.35), "a million?", pos="center", size="large", color="accent")
    child(c, 7.3, 0.0, "Lan", s=S)
    child(c, 9.2, 0.0, "Kim", s=S * 0.95)
