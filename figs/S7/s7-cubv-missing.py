"""S7, Chapter 10, fig:cubv-missing. Find a missing edge from the volume. (a) A box 6 cm long and 5 cm wide has a
volume of 120 cubic centimetres; its height is 120 / (6 x 5) = 4 cm. (b) A cube has a volume of 64 cubic
centimetres; its edge is 4 cm, because 4 x 4 x 4 = 64.

Method: the boxes are drawn at their true sizes, 6 by 5 by 4 and 4 by 4 by 4, with "?" on the missing edges. The
asserts check the two answers.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import P, box, dim, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W, V = 6, 5, 120
H = V // (L * W)
assert H * L * W == V and H == 4
E_ = [e for e in range(1, 10) if e ** 3 == 64]
assert E_ == [4]
S = E_[0]


@figure("s7-cubv-missing", size=(FULL * 0.85, 1.55), panels=2, share=True, alt="(a) A box 6 cm long and 5 cm wide with a volume of 120 cubic centimetres. Its height is marked with a question mark. (b) A cube with a volume of 64 cubic centimetres. Its edge is marked with a question mark.")
def cubv_missing(a, b):
    kid(a)
    kid(b)
    box(a, L, W, H)
    dim(a, P(0, 0, 0), P(L, 0, 0), "6 cm", "below")
    dim(a, P(L, 0, 0), P(L, W, 0), "5 cm", "below right")
    dim(a, P(0, 0, 0), P(0, 0, H), "?", "left")
    a.text(P(L / 2, 0, H / 2), "120 cm$^3$", size="normalsize")
    a.caption = "the height?"
    box(b, S, S, S)
    dim(b, P(0, 0, 0), P(S, 0, 0), "?", "below")
    b.text(P(S / 2, 0, S / 2), "64 cm$^3$", size="normalsize")
    b.caption = "the edge?"
