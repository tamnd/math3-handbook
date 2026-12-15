"""S5, Chapter 9, fig:mul-ribbon. 2/3 of 3/4 of a metre: a strip of one metre cut into 4 equal parts, 3 shaded (Lan's
3/4 m); a brace over the 3 parts reads 3/4 m, and a brace under the first 2 of them reads 2/3 of it = 1/2 m.

Method: 2/3 of 3 quarters is 2 quarters, and 2/4 = 1/2; the program checks 2/3 x 3/4 = 1/2.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import hatch, kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

L, H = 8.0, 0.8
assert F(2, 3) * F(3, 4) == F(2, 4) == F(1, 2)


@figure("s5-mul-ribbon", size=(WIDE, 1.7), alt="A strip one metre long cut into four equal parts. The first three parts are shaded, with a brace over them reading three quarters of a metre. The first two parts are also hatched, with a brace under them reading one half of a metre.")
def ribbon(c):
    kid(c)
    strip(c, 4, 3, length=L, h=H)
    for i in range(2):
        hatch(c, i * L / 4, 0, (i + 1) * L / 4, H)
    c.brace((0, H + 0.1), (3 * L / 4, H + 0.1), r"\frac{3}{4}\,\mathrm{m}")
    c.brace((L / 2, -0.1), (0, -0.1), r"\frac{2}{3}\ \text{of}\ \frac{3}{4}\,\mathrm{m} = \frac{1}{2}\,\mathrm{m}")
    c.label((L + 0.2, H / 2), r"1\,\mathrm{m}", pos="right")
