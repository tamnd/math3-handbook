"""S6, Chapter 10, fig:pcof-opening. A book at the school fair costs 40. A sign says 25 % off. Under the sign, a bar of
40 is cut into 4 equal parts of 10. Three parts are shaded (the price that Lan pays, 30) and one part is hatched (the
part that she saves, 10).

Method: bar_model() with 4 parts of PRICE / 4; the asserts check that 25 % of 40 is a quarter of 40 and that the two
braces add to the price.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, bar_model, hatch, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

PRICE, PCT = 40, 25
OFF = F(PCT, 100) * PRICE
assert F(PCT, 100) == F(1, 4) and OFF == 10 and PRICE - OFF == 30
U = 0.11


@figure("s6-pcof-opening", size=(WIDE, 1.9), alt="A sign says 25 percent off. A bar of 40 is cut into 4 parts of 10. Three parts are shaded: Lan pays 30. One part is hatched: she saves 10.")
def opening(c):
    kid(c)
    rect(c, -2.4, 0.0, -0.6, 1.1, fill="white", width=1.2)
    c.label((-1.5, 0.75), "25\\,\\%", pos="center", size="Large")
    c.text((-1.5, 0.3), "off", pos="center")
    xs = bar_model(c, [PRICE / 4] * 4, labels=["10"] * 3 + [""], unit=U, h=0.7, shade={0, 1, 2}, total="40",
                   under=[(0, 3, "\\text{pay } 30"), (3, 4, "\\text{save } 10")])
    rect(c, xs[3], 0.0, xs[4], 0.7, fill=LIGHT, width=0.8)
    hatch(c, xs[3], 0.0, xs[4], 0.7)
