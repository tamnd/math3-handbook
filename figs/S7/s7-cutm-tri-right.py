"""S7, Chapter 7, fig:cutm-tri-right. A triangle is half of a rectangle. (a) A diagonal cuts a rectangle 6 cm by
4 cm into two right triangles that are the same, so each is 24 / 2 = 12 cm². (b) A triangle with base 6 cm and
height 4 cm inside a rectangle 6 cm by 4 cm. The height cuts the rectangle into two rectangles, and each one is half
shaded (pieces 1) and half white (pieces 2). So the triangle is half the rectangle: 12 cm².

Method: rectangle (0,0) to (6,4); in (b) the triangle (0,0), (6,0), (2,4) and the height x = 2. The asserts check that
each shaded piece has the same area as the white piece with the same number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, area, dim, kid, mid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

R = rect(0, 0, 6, 4)
LOW = [(0, 0), (6, 0), (6, 4)]
assert area(LOW) * 2 == area(R) == 24
T = [(0, 0), (6, 0), (2, 4)]
S1, W1 = [(0, 0), (2, 0), (2, 4)], [(0, 0), (2, 4), (0, 4)]
S2, W2 = [(2, 0), (6, 0), (2, 4)], [(2, 4), (6, 0), (6, 4)]
assert area(S1) == area(W1) == 4 and area(S2) == area(W2) == 8
assert area(T) == area(S1) + area(S2) == area(R) / 2 == 12


@figure("s7-cutm-tri-right", size=(FULL, 1.55), panels=2, share=True, alt="(a) A rectangle 6 cm by 4 cm cut by a diagonal into two right triangles; the lower one is shaded. (b) A rectangle 6 cm by 4 cm with a shaded triangle inside it that has the whole bottom side as its base and its top corner on the top side. A dashed height cuts the rectangle into two parts. In each part the shaded piece and the white piece have the same number, 1 or 2.")
def cutm_tri_right(a, b):
    for k in (a, b):
        kid(k)
        dim(k, (0, 0), (6, 0), "6 cm", "below")
        dim(k, (0, 0), (0, 4), "4 cm", "left")
    a.polygon(LOW, fill=LIGHT, color=None)
    a.polygon(R, fill=None, width=0.9)
    a.segment((0, 0), (6, 4), width=0.9)
    a.caption = "half of a rectangle"
    b.polygon(T, fill=LIGHT, color=None)
    b.polygon(R, fill=None, width=0.9)
    b.polygon(T, fill=None, width=0.9)
    b.segment((2, 4), (2, 0), width=0.7, dash="dashed")
    for piece, n in ((S1, "1"), (W1, "1"), (S2, "2"), (W2, "2")):
        b.text(mid(piece), n)
    b.caption = "two halves"
