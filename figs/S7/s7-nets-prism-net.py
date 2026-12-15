"""S7, Chapter 11, fig:nets-prism-net. (a) A triangular prism like a tent, 8 cm long, with ends that are triangles
with sides of 5 cm, 5 cm and 6 cm and a height of 4 cm. (b) Its net: three rectangles 8 cm long in a row, 5 cm,
6 cm and 5 cm wide, with a triangle on each long side of the middle rectangle.

Method: the end triangle has corners (0, 0), (6, 0) and (3, 4), so its slanted sides are 5 long. The asserts check
the sides, the counts of the prism (5 faces, 6 vertices, 9 edges), the width of the row 5 + 6 + 5 = 16 (the
perimeter of the triangle) and the surface area 2 x 12 + 8 x 16 = 152 of ex:nets-tent.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, MID, SHADE, counts, kid, prism, proj, solid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

END = [(0, 0), (6, 0), (3, 4)]
LONG = 8
V, F = prism(END, LONG)
assert counts(V, F) == (5, 6, 9)
SIDES = [math.dist(END[i], END[(i + 1) % 3]) for i in range(3)]
assert SIDES == [6, 5, 5]
ROW = [(0, 5), (5, 11), (11, 16)]
assert [b - a for a, b in ROW] == [5, 6, 5] and ROW[-1][1] == sum(SIDES) == 16
TRI = [[(5, 0), (11, 0), (8, -4)], [(5, LONG), (11, LONG), (8, LONG + 4)]]
assert 2 * (6 * 4 / 2) + LONG * 16 == 152


@figure("s7-nets-prism-net", size=(FULL, 2.1), panels=2, ratios=(9.5, 16), share=True, alt="(a) A prism like a tent, 8 cm long, with triangles at its ends. (b) Its net: three rectangles in a row, 5, 6 and 5 cm wide and 8 cm long, with a triangle above and below the middle rectangle.")
def nets_prism_net(a, b):
    kid(a)
    kid(b)
    solid(a, V, F, at=(0, 3), fills=[SHADE, SHADE, MID, LIGHT, LIGHT])
    a.text(proj((3, 0, 0), (0, 3)), "6 cm", pos="below", size="small")
    a.text(proj((1.5, 2, 0), (0, 3)), "5 cm", pos="left", size="small")
    a.text(proj((6, 0, LONG / 2), (0, 3)), "8 cm", pos="below right", size="small")
    a.caption = "the prism"
    for x0, x1 in ROW:
        b.polygon([(x0, 0), (x1, 0), (x1, LONG), (x0, LONG)], fill=MID if x1 - x0 == 6 else LIGHT, width=0.9)
    for t in TRI:
        b.polygon(t, fill=SHADE, width=0.9)
    b.text((2.5, LONG), "5 cm", pos="above", size="small")
    b.text((8, LONG / 2), "6 cm", size="small")
    b.text((13.5, LONG), "5 cm", pos="above", size="small")
    b.text((16, LONG / 2), "8 cm", pos="right", size="small")
    b.caption = "a net"
