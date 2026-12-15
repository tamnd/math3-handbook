"""S7, Chapter 6, fig:arect-plan. The plan of Ben's flat, 10 m by 7 m, with five rooms: living room 6 x 4 = 24,
kitchen 4 x 4 = 16, bedroom 5 x 3 = 15, hall 3 x 3 = 9 and bathroom 2 x 3 = 6 square metres. The rooms add up to
70 = 10 x 7.

Method: the rooms are rect() pieces that tile the flat; the asserts check the sum and that no two overlap.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, area, dim, kid, mid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

ROOMS = {
    "living room": rect(0, 3, 6, 4),
    "kitchen": rect(6, 3, 4, 4),
    "bedroom": rect(0, 0, 5, 3),
    "hall": rect(5, 0, 3, 3),
    "bath": rect(8, 0, 2, 3),
}
assert [area(r) for r in ROOMS.values()] == [24, 16, 15, 9, 6]
assert sum(area(r) for r in ROOMS.values()) == area(rect(0, 0, 10, 7)) == 70


def overlap(a, b):
    return min(a[2][0], b[2][0]) > max(a[0][0], b[0][0]) and min(a[2][1], b[2][1]) > max(a[0][1], b[0][1])


rs = list(ROOMS.values())
assert not any(overlap(rs[i], rs[j]) for i in range(5) for j in range(i + 1, 5))


@figure("s7-arect-plan", size=(WIDE, 1.75), alt="The plan of a flat 10 m long and 7 m wide. At the top are a living room 6 m by 4 m and a kitchen 4 m by 4 m. At the bottom are a bedroom 5 m by 3 m, a hall 3 m by 3 m and a bathroom 2 m by 3 m.")
def arect_plan(c):
    kid(c)
    for name, r in ROOMS.items():
        c.polygon(r, fill=LIGHT, width=1.1)
        c.text(mid(r), name)
    dim(c, (0, 7), (6, 7), "6 m", "above")
    dim(c, (6, 7), (10, 7), "4 m", "above")
    dim(c, (0, 0), (5, 0), "5 m", "below")
    dim(c, (5, 0), (8, 0), "3 m", "below")
    dim(c, (8, 0), (10, 0), "2 m", "below")
    dim(c, (0, 0), (0, 3), "3 m", "left")
    dim(c, (0, 3), (0, 7), "4 m", "left")
