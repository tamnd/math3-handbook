"""S5, Chapter 6, fig:common-opening. Two ribbons tied end to end against one metre: (top) a strip of 1 m, (middle) a
ribbon of 1/2 m (shaded) and a ribbon of 1/3 m (hatched) end to end, (bottom) a ribbon of 2/5 m, Ben's answer. A
dashed line at 1/2 m shows that 2/5 m is shorter than the first ribbon alone.

Method: the lengths are Fractions of the metre; the program checks that 1/2 + 1/3 = 5/6 and that 2/5 < 1/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import LIGHT, SHADE, fr, hatch, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, H = 7.0, 0.7
A, B, BEN = F(1, 2), F(1, 3), F(2, 5)
assert A + B == F(5, 6) and BEN < A


@figure("s5-common-opening", size=(FULL, 2.3), alt="A strip of one metre. Under it, a shaded ribbon of one half metre and a hatched ribbon of one third metre end to end; together they reach five sixths of the metre. At the bottom, Ben's ribbon of two fifths metre, shorter than the half metre alone.")
def opening(c):
    kid(c)
    rect(c, 0, 0, L, H)
    c.label((L / 2, H / 2), "1\\text{ m}", pos="center")
    y = -1.1
    xa, xb = L * float(A), L * float(A + B)
    rect(c, 0, y, xa, y + H, fill=SHADE)
    c.label((xa / 2, y + H / 2), fr(A), pos="center")
    rect(c, xa, y, xb, y + H, fill=LIGHT)
    hatch(c, xa, y, xb, y + H)
    c.label(((xa + xb) / 2, y + H / 2), fr(B), pos="center", halo=True)
    y2 = -2.2
    xc = L * float(BEN)
    rect(c, 0, y2, xc, y2 + H, fill="white")
    c.label((xc / 2, y2 + H / 2), fr(BEN), pos="center")
    c.segment((xa, y2 - 0.2), (xa, y + H + 0.15), color="accent", width=1.0, dash="dashed")
    c.text((L + 0.3, H / 2), "one metre", pos="right")
    c.text((L + 0.3, y + H / 2), "Lan and Kim", pos="right")
    c.text((L + 0.3, y2 + H / 2), "Ben's answer", pos="right")
