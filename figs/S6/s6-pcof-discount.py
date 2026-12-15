"""S6, Chapter 10, fig:pcof-discount. A coat costs 80 and has 20 % off. The bar for 80 is cut into 5 equal parts of
16, since 20 % is one fifth. Four parts are shaded: Kim pays 64, which is 80 % of the price. One part is hatched: the
discount, 16, which is 20 %.

Method: bar_model() with 5 parts of 16, the last part hatched; the asserts check 20 % = 1/5, 80 / 5 = 16 and
64 + 16 = 80.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, bar_model, hatch, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

PRICE, PCT = 80, 20
OFF = F(PCT, 100) * PRICE
assert F(PCT, 100) == F(1, 5) and OFF == 16 and PRICE - OFF == 64 and F(100 - PCT, 100) * PRICE == 64
U = 0.055
H = 0.7


@figure("s6-pcof-discount", size=(WIDE, 1.7), alt="A bar for a price of 80 cut into 5 parts of 16. Four parts are shaded: pay 64, which is 80 percent. One part is hatched: 16 off, which is 20 percent.")
def discount(c):
    kid(c)
    xs = bar_model(c, [16] * 5, labels=["16"] * 4 + [""], unit=U, h=H, shade={0, 1, 2, 3},
                   total="80 = 100\\,\\%", size="normalsize",
                   under=[(0, 4, "\\text{pay } 64 = 80\\,\\%"), (4, 5, "\\text{off } 16")])
    rect(c, xs[4], 0.0, xs[5], H, fill=LIGHT, width=0.8)
    hatch(c, xs[4], 0.0, xs[5], H)
