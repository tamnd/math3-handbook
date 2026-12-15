"""S7, Chapter 11, fig:nets-room. The net of a room 5 m long, 4 m wide and 2.5 m high. The floor (5 by 4) is in the
middle, the four walls fold up round it, and the ceiling hangs from the back wall. The front wall has a door 1 m
wide and 2 m high, and the right wall has a window 1.5 m wide and 1 m high. The floor is grey because Ben does not
paint it.

Method: the net is a list of rectangles in metres. The asserts check the sizes of the walls and the sum of
ex:nets-room: 2 x 12.5 + 2 x 10 + 20 - 2 - 1.5 = 61.5 square metres to paint, and 7 tins of 10 square metres.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, PALE, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

FLOOR = (2.5, 2.5, 7.5, 6.5)
WALLS = {"front wall": (2.5, 0, 7.5, 2.5), "back wall": (2.5, 6.5, 7.5, 9), "left wall": (0, 2.5, 2.5, 6.5), "right wall": (7.5, 2.5, 10, 6.5)}
CEILING = (2.5, 9, 7.5, 13)
DOOR = (4, 0.5, 5, 2.5)
WINDOW = (8.5, 3.75, 9.5, 5.25)


def area(r):
    return (r[2] - r[0]) * (r[3] - r[1])


assert sorted(area(r) for r in WALLS.values()) == [10, 10, 12.5, 12.5]
assert area(FLOOR) == area(CEILING) == 20
# the door stands on the floor: its bottom is on the edge between the front wall and the floor
assert DOOR[3] == FLOOR[1] and (DOOR[2] - DOOR[0], DOOR[3] - DOOR[1]) == (1, 2)
# on the right wall, the height is across (x) and the width is along the wall (y)
assert (WINDOW[3] - WINDOW[1], WINDOW[2] - WINDOW[0]) == (1.5, 1)
PAINT = sum(area(r) for r in WALLS.values()) + area(CEILING) - area(DOOR) - area(WINDOW)
assert PAINT == 61.5 and math.ceil(PAINT / 10) == 7


def rect(c, r, fill, width=0.9):
    x0, y0, x1, y1 = r
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, width=width)


@figure("s7-nets-room", size=(WIDE, 2.6), alt="The net of a room: the floor in the middle, four walls round it, and the ceiling beyond the back wall. The front wall has a door and the right wall has a window.")
def nets_room(c):
    kid(c)
    rect(c, FLOOR, PALE)
    c.text((5, 4.5), "floor", size="small")
    c.text((5, 3.6), "not painted", size="footnotesize")
    for name, r in WALLS.items():
        rect(c, r, LIGHT)
    c.text((6.25, 1.25), "front", size="footnotesize")
    c.text((5, 7.75), "back wall", size="small")
    c.text((1.25, 4.5), "left", size="footnotesize")
    c.text((8.75, 3.1), "right", size="footnotesize")
    rect(c, CEILING, LIGHT)
    c.text((5, 11), "ceiling", size="small")
    rect(c, DOOR, "white", 0.7)
    c.text((4, 1.5), "door", pos="left", size="footnotesize")
    rect(c, WINDOW, "white", 0.7)
    c.text((8.75, 5.6), "window", size="scriptsize")
    c.text((5, 0), "5 m", pos="below", size="small")
    c.text((10, 4.5), "4 m", pos="right", size="small")
    c.text((8.75, 2.5), "2.5 m", pos="below", size="small")
