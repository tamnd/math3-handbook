"""S7, Chapter 6, fig:arect-game. The game "Area or fence?" after one round. Lan rolls 6 and 1 and draws a rectangle
6 by 1: area 6, perimeter 14. Ben rolls 3 and 3 and draws a square 3 by 3: area 9, perimeter 12. Ben wins if the
coin says area, and Lan wins if it says fence.

Method: the rectangles sit on a light grid; the asserts check the areas and perimeters.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, SHADE, area, kid, perimeter, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib import school as sk  # noqa: E402

LAN = rect(1, 1, 6, 1)
BEN = rect(10, 1, 3, 3)
assert (area(LAN), perimeter(LAN)) == (6, 14)
assert (area(BEN), perimeter(BEN)) == (9, 12)


@figure("s7-arect-game", size=(FULL, 1.6), alt="Square paper with two shapes. On the left, two dice show 6 and 1, and Lan has drawn a rectangle 6 squares by 1 square, with area 6 and perimeter 14. On the right, two dice show 3 and 3, and Ben has drawn a square 3 by 3, with area 9 and perimeter 12.")
def arect_game(c):
    kid(c)
    c.grid(0, 14, 0, 5, step=1)
    c.polygon(LAN, fill=LIGHT, width=1.0)
    c.polygon(BEN, fill=SHADE, width=1.0)
    for x in range(2, 7):
        c.segment((x, 1), (x, 2), width=0.35)
    for x in (11, 12):
        c.segment((x, 1), (x, 4), width=0.35)
    for y in (2, 3):
        c.segment((10, y), (13, y), width=0.35)
    sk.die(c, 6, at=(-1.0, 3.4), size=0.9)
    sk.die(c, 1, at=(-1.0, 2.2), size=0.9)
    sk.die(c, 3, at=(15.0, 3.4), size=0.9)
    sk.die(c, 3, at=(15.0, 2.2), size=0.9)
    c.text((4, 2.3), "Lan", pos="above")
    c.text((4, 1), "area 6, fence 14", pos="below")
    c.text((11.5, 4), "Ben", pos="above")
    c.text((11.5, 1), "area 9, fence 12", pos="below")
