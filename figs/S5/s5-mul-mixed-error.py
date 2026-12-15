"""S5, Chapter 9, fig:mul-mixed-error. 2 1/2 x 2 1/2 with the area model: a square 2 1/2 by 2 1/2 cut at 2 both ways
into four pieces, 2 x 2 = 4, two pieces 2 x 1/2 = 1 (hatched: the pieces that are often forgotten) and 1/2 x 1/2 = 1/4.

Method: the pieces add to 4 + 1 + 1 + 1/4 = 6 1/4, and the program checks that this is 5/2 x 5/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, fr, hatch, kid, mixed, rect  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

W, P = 2, F(1, 2)
assert W * W + 2 * W * P + P * P == F(5, 2) ** 2 == F(25, 4)
U = 1.2


@figure("s5-mul-mixed-error", size=(HALF, 2.6), alt="A square two and a half by two and a half, cut into four pieces: a big piece of 4, two hatched pieces of 1, and a small corner piece of one quarter.")
def mixed_error(c):
    kid(c)
    a, b = W * U, float(W + P) * U
    rect(c, 0, 0, a, a, fill=SHADE)
    rect(c, a, 0, b, a, fill=LIGHT)
    hatch(c, a, 0, b, a)
    rect(c, 0, a, a, b, fill=LIGHT)
    hatch(c, 0, a, a, b)
    rect(c, a, a, b, b, fill="white")
    c.label((a / 2, a / 2), "4", pos="center")
    c.label(((a + b) / 2, (a + b) / 2), fr(1, 4), pos="center", size="normalsize")
    c.brace((a, -0.1), (0, -0.1), "2")
    c.brace((b, -0.1), (a, -0.1), fr(1, 2))
    c.brace((-0.1, 0), (-0.1, a), "2")
    c.brace((-0.1, a), (-0.1, b), fr(1, 2))
    c.label((b / 2, b + 0.2), r"\text{area} = " + mixed(F(25, 4)), pos="above")
