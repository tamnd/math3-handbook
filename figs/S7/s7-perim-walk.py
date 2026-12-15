"""S7, Chapter 5, fig:perim-walk. An ant walks around two shapes. (a) A triangle with sides 4 cm, 3 cm and 5 cm:
the perimeter is 12 cm. (b) A house shape with sides 4, 2, 2.5, 2.5 and 2 cm: the perimeter is 13 cm.

Method: the corners are given in centimetres, the side lengths are computed from them, and asserts check that they
are the numbers on the labels.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, kid, perimeter, side_label, sides, walk  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TRI = [(0, 0), (4, 0), (0, 3)]
HOUSE = [(0, 0), (4, 0), (4, 2), (2, 3.5), (0, 2)]
assert [round(s, 9) for s in sides(TRI)] == [4, 5, 3] and perimeter(TRI) == 12
assert [round(s, 9) for s in sides(HOUSE)] == [4, 2, 2.5, 2.5, 2] and round(perimeter(HOUSE), 9) == 13


def fmt(s):
    s = round(s, 9)
    return (str(int(s)) if s == int(s) else str(s)) + "\\text{ cm}"


@figure("s7-perim-walk", size=(FULL, 1.7), panels=2, alt="An ant walks around a triangle with sides 4, 5 and 3 centimetres, and around a house shape with sides 4, 2, 2.5, 2.5 and 2 centimetres.")
def walk_fig(a, b):
    for c, pts, cap in ((a, TRI, "4 + 5 + 3 = 12 cm"), (b, HOUSE, "4 + 2 + 2.5 + 2.5 + 2 = 13 cm")):
        kid(c, "normalsize")
        c.polygon(pts, fill=LIGHT, width=1.2)
        walk(c, pts, d=0.32, trim=0.3)
        for p, q, s in zip(pts, pts[1:] + pts[:1], sides(pts)):
            side_label(c, p, q, fmt(s), gap=12)
        c.point(pts[0], r=2.6, color="accent")
        c.caption = cap
    a.right_angle(TRI[0], TRI[1], TRI[2], s=6)
