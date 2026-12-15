"""S6, Chapter 5, fig:dmul-part-of. Two bar models: (top) a bar of 8 cut into 2 halves with 1 half shaded, 0.5 x 8 =
4; (bottom) a bar of 20 cut into 10 tenths of 2 each, with 3 tenths shaded, 0.3 x 20 = 6.

Method: bar_model() with equal parts; the size of a part is the whole divided by the number of parts, and the program
checks 8 / 2 = 4, 20 / 10 = 2 and 3 x 2 = 6.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import bar_model, dec, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

assert dec(F("0.5") * 8) == "4" and dec(F("0.3") * 20) == "6" and 20 // 10 == 2
U = 4.8


@figure("s6-dmul-part-of", size=(WIDE, 2.2), alt="Two bars. The first bar is 8 long and cut into 2 halves; one half is shaded and is 4. The second bar is 20 long and cut into 10 equal parts of 2; three parts are shaded and make 6.")
def part_of(c):
    kid(c)
    bar_model(c, [U / 2] * 2, labels=["4", ""], at=(0, 1.55), shade={0}, total="8", h=0.6)
    c.text((-0.2, 1.85), "0.5 of 8", pos="left", size="normalsize")
    bar_model(c, [U / 10] * 10, labels=["2"] * 3 + [""] * 7, at=(0, 0), shade={0, 1, 2}, total="20", h=0.6,
              under=[(0, 3, "6")], size="normalsize")
    c.text((-0.2, 0.3), "0.3 of 20", pos="left", size="normalsize")
