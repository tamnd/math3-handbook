"""S12, Chapter 11, fig:cyl-prism-net. The net of a prism 6 cm long whose ends are triangles with the sides 3 cm,
4 cm and 5 cm. The three side faces lie in a row and make one rectangle 6 cm high and 3 + 4 + 5 = 12 cm long, the
perimeter of the end.

Method: plain plane geometry. The rectangles are 3, 4 and 5 wide and 6 high. Each end is a right triangle with the
legs 3 and 4; its leg 4 lies on the top or the bottom side of the middle rectangle, and its leg 3 lies along the
line between the first two rectangles. The code checks the area 6 of each triangle and the total area
2 * 6 + 12 * 6 = 84.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import FRONT, SIDE, TOP, area2  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, C, H = 3.0, 4.0, 5.0, 6.0
X = [0.0, A, A + B, A + B + C]
TOP_TRI = [(A, H), (A + B, H), (A, H + A)]
BOT_TRI = [(A, 0.0), (A, -A), (A + B, 0.0)]
assert abs(abs(area2(TOP_TRI)) - 6) < 1e-12 and abs(abs(area2(BOT_TRI)) - 6) < 1e-12
assert abs(2 * 6 + (A + B + C) * H - 84) < 1e-12


@figure("s12-cyl-prism-net", size=(WIDE * 0.7, 2.1), alt="The net of a triangular prism. Three rectangles stand side by side, 3, 4 and 5 centimetres wide and 6 centimetres high, and together make a rectangle 12 centimetres long. A right triangle with the sides 3, 4 and 5 centimetres is joined to the top of the middle rectangle, and another to its bottom.")
def prism_net(c):
    for x0, x1, f in zip(X, X[1:], (FRONT, SIDE, FRONT)):
        c.polygon([(x0, 0), (x1, 0), (x1, H), (x0, H)], fill=f)
    c.polygon(TOP_TRI, fill=TOP)
    c.polygon(BOT_TRI, fill=TOP)
    for x0, x1, t in zip(X, X[1:], ("3", "4", "5")):
        c.text(((x0 + x1) / 2, H / 2), t + " cm", pos="center")
    c.brace((X[-1], -A - 0.2), (0.0, -A - 0.2), "12 cm", math=False)
    c.text((X[-1], H / 2), "6 cm", pos="right")
