"""S5, Chapter 11, fig:fst-before-after. Kim had 48 stamps, gave 1/3 to Ben and then 1/4 of the rest to Lan. Top: the
bar in 3 units, the first shaded (Ben), with a brace 48 over it. Bottom: the same bar in 6 units; 2 shaded (Ben), 1
hatched (Lan), 3 white with a brace ? under them.

Method: the rest is 2/3, and 1/4 of it is 1/6 of the whole; the program checks 48 - 16 - 8 = 24 = 3/6 of 48.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, bar_model, fr, hatch, kid, rect, strip  # noqa: E402,F401

from mhb.figlib import FULL, WIDE, figure  # noqa: E402,F401

L, H, W = 7.2, 0.7, 48
assert F(1, 4) * F(2, 3) == F(1, 6)
assert W - W // 3 - (W - W // 3) // 4 == 24 == F(3, 6) * W


@figure("s5-story-before-after", size=(FULL, 2.8), alt="Two bars of the same length. The top bar has three equal units with the first shaded and the word Ben in it, and a brace over it that says 48. The bottom bar has six equal units: two shaded, one hatched with a brace under it that says Lan, and three white with a brace under them that says question mark.")
def before_after(c):
    kid(c)
    xs = strip(c, 3, shade={0}, at=(0, 1.4), length=L, h=H, labels=[r"\text{Ben}", "", ""])
    c.brace((0, 1.4 + H + 0.1), (L, 1.4 + H + 0.1), str(W))
    ys = strip(c, 6, shade={0, 1}, hatched={2}, at=(0, 0), length=L, h=H)
    c.brace((ys[3], -0.1), (ys[2], -0.1), r"\text{Lan}")
    c.brace((ys[6], -0.1), (ys[3], -0.1), "?")
    assert abs(xs[1] - ys[2]) < 1e-9
