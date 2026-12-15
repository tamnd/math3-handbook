"""S7, Chapter 7, fig:cutm-tri-obtuse. A triangle whose height is outside it. (a) The obtuse triangle ABC: base AB =
4 cm, and the height from C falls onto the base drawn longer, at H; CH = 3 cm. (b) The big right triangle AHC minus
the small right triangle BHC (dashed) is the triangle ABC: 7 x 3 / 2 - 3 x 3 / 2 = 10.5 - 4.5 = 6 = 4 x 3 / 2.

Method: A(0,0), B(4,0), C(7,3), H(7,0). The asserts check the angle at B is obtuse and the areas.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, PALE, area, dim, height, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B, C, H = (0, 0), (4, 0), (7, 3), (7, 0)
T = [A, B, C]
assert (A[0] - B[0]) * (C[0] - B[0]) + (A[1] - B[1]) * (C[1] - B[1]) < 0
BIG, SMALL = [A, H, C], [B, H, C]
assert area(BIG) == 10.5 and area(SMALL) == 4.5
assert area(BIG) - area(SMALL) == area(T) == 4 * 3 / 2


def names(k):
    k.label(A, "A", pos="below left")
    k.label(B, "B", pos="below")
    k.label(C, "C", pos="above")
    k.label(H, "H", pos="below right")


@figure("s7-cutm-tri-obtuse", size=(FULL, 1.45), panels=2, share=True, alt="(a) An obtuse triangle ABC with a base AB of 4 cm. The base is drawn longer with dots to a point H, and a dashed height of 3 cm goes from C straight down to H, outside the triangle. (b) The big right triangle AHC, with the small right triangle BHC dashed and pale. The triangle ABC is what is left.")
def cutm_tri_obtuse(a, b):
    for k in (a, b):
        kid(k)
        names(k)
    a.polygon(T, fill=LIGHT, width=0.9)
    a.segment(B, (7.5, 0), width=0.6, dash="dotted")
    height(a, C, H, A, "3 cm", pos="right")
    dim(a, A, B, "4 cm", "below")
    a.caption = "the height is outside"
    b.polygon(T, fill=LIGHT, color=None)
    b.polygon(SMALL, fill=PALE, width=0.6, dash="dashed")
    b.polygon(BIG, fill=None, width=0.9)
    b.segment(B, C, width=0.9)
    b.right_angle(H, A, C, s=5)
    b.arrow((0, -1.25), (7, -1.25), width=0.5, both=True)
    b.text((3.5, -1.25), "7 cm", pos="below")
    dim(b, H, C, "3 cm", "right")
    b.caption = "big minus small"
