"""S7, Chapter 5, fig:perim-half-way. Why the perimeter of a rectangle is 2 x (length + width). A rectangle 8 cm
long and 5 cm wide. The walk from one corner to the opposite corner, along the bottom and up the right side, is
8 + 5 = 13 cm. The way back, along the top and down the left side, has the same two lengths, so the whole walk is
2 x 13 = 26 cm. Marks show the two pairs of equal sides.

Method: the corners come from L and W; an assert checks 2 x (L + W) against the perimeter of the corners.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, kid, offset, perimeter  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

L, W = 8, 5
A, B, C, D = (0, 0), (L, 0), (L, W), (0, W)
assert perimeter([A, B, C, D]) == 2 * (L + W) == 26


@figure("s7-perim-half-way", size=(WIDE, 2.2), alt="A rectangle 8 centimetres long and 5 centimetres wide. The bottom and the right side are drawn thick, and together they are 8 plus 5, which is 13 centimetres. The top and the left side are drawn dashed and are 13 centimetres too.")
def half_way(c):
    kid(c, "normalsize")
    c.polygon([A, B, C, D], fill=LIGHT, color=None)
    c.path([A, B, C], color="accent", width=2.4)
    c.path([C, D, A], color="ink", width=1.6, dash="dashed")
    c.equal_marks(A, B, 1)
    c.equal_marks(D, C, 1)
    c.equal_marks(B, C, 2)
    c.equal_marks(A, D, 2)
    for v, p, q in ((A, B, D), (B, C, A), (C, D, B), (D, A, C)):
        c.right_angle(v, p, q, s=6)
    c.label((L / 2, 0), "8\\text{ cm}", pos="below", gap=6)
    c.label((L, W / 2), "5\\text{ cm}", pos="right", gap=10)
    c.label((L / 2, W), "8\\text{ cm}", pos="above", gap=6)
    c.label((0, W / 2), "5\\text{ cm}", pos="left", gap=10)
    c.text((L / 2, W / 2 + 0.6), "there: 8 + 5 = 13 cm", color="accent")
    c.text((L / 2, W / 2 - 0.6), "back: 8 + 5 = 13 cm")
    c.point(A, r=2.6, color="accent")
    c.point(C, r=2.6, color="accent")
