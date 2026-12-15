"""S7, Chapter 6, fig:arect-ladder. The units of area in a row, from the biggest to the smallest: km², ha, m², cm²,
mm². To go one step to the right (to a smaller unit), multiply by 100, 10 000, 10 000 and 100; to go one step to
the left, divide by the same number.

Method: the factors are the squares of the length factors (1 km = 1000 m and 1 ha is 100 m by 100 m, 1 m = 100 cm,
1 cm = 10 mm); the asserts check them.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

UNITS = ["km²", "ha", "m²", "cm²", "mm²"]
FACTORS = [100, 10_000, 10_000, 100]
assert 1000 ** 2 // 10_000 == FACTORS[0] and 100 ** 2 == FACTORS[1] and 100 ** 2 == FACTORS[2] and 10 ** 2 == FACTORS[3]
NAMES = ["× 100", "× 10 000", "× 10 000", "× 100"]
BACKS = ["÷ 100", "÷ 10 000", "÷ 10 000", "÷ 100"]
STEP, W, H = 3.0, 1.3, 0.8


@figure("s7-arect-ladder", size=(FULL, 1.2), alt="Five boxes in a row: square kilometre, hectare, square metre, square centimetre and square millimetre. Arrows above go to the right and say times 100, times 10 000, times 10 000 and times 100. Arrows below go to the left and say divide by the same numbers.")
def arect_ladder(c):
    kid(c)
    for i, u in enumerate(UNITS):
        x = i * STEP
        c.polygon(rect(x - W / 2, -H / 2, W, H), fill=LIGHT, width=0.9)
        c.text((x, 0), u)
    for i in range(4):
        x0, x1 = i * STEP + W / 2 + 0.1, (i + 1) * STEP - W / 2 - 0.1
        c.path([(x0, 0.2), ((x0 + x1) / 2, 0.75), (x1, 0.2)], arrow="->", width=0.6, smooth=True)
        c.text(((x0 + x1) / 2, 0.75), NAMES[i], pos="above")
        c.path([(x1, -0.2), ((x0 + x1) / 2, -0.75), (x0, -0.2)], arrow="->", width=0.6, smooth=True)
        c.text(((x0 + x1) / 2, -0.75), BACKS[i], pos="below")
    c.text((-W / 2 - 0.2, 0.75), "to a smaller unit", pos="left", size="small")
    c.text((-W / 2 - 0.2, -0.75), "to a bigger unit", pos="left", size="small")
