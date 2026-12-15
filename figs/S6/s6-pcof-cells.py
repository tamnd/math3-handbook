"""S6, Chapter 10, fig:pcof-cells. A bag of 300 g of rice is spread over a hundred square, so each cell holds 3 g, 1 %
of the rice. 35 cells are shaded: 35 % of the rice, 35 x 3 = 105 g.

Method: hundred_square(35); the asserts check 300 / 100 = 3 and 35 x 3 = 105 = 35 / 100 of 300.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import hundred_square, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WHOLE, P = 300, 35
CELL = F(WHOLE, 100)
assert CELL == 3 and P * CELL == F(P, 100) * WHOLE == 105
W = 2.4


@figure("s6-pcof-cells", size=(WIDE, 2.2), alt="A hundred square for 300 grams of rice. Each cell is 3 grams. 35 cells are shaded, which is 105 grams.")
def cells_fig(c):
    kid(c)
    hundred_square(c, P, w=W)
    c.brace((0, W + 0.1), (W, W + 0.1), "300 \\text{ g} = 100\\,\\%", size="normalsize")
    c.label((W + 0.3, W - 0.5), "1 \\text{ cell} = 1\\,\\% = 3 \\text{ g}", pos="right", size="normalsize")
    c.label((W + 0.3, W - 1.3), "35 \\text{ cells} = 35\\,\\%", pos="right", size="normalsize")
    c.label((W + 0.3, W - 1.9), "35 \\times 3 = 105 \\text{ g}", pos="right", size="normalsize")
