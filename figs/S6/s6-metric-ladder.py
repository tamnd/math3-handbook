"""S6, Chapter 8, fig:metric-ladder. A staircase of four units of length: km, m, cm and mm. An arrow down each step
says what to multiply by to go to the smaller unit (x 1000, x 100, x 10); an arrow up says what to divide by.

Method: the factors come from the lengths of the units in millimetres (1000000, 1000, 10, 1); an assert checks that
each factor is the quotient of two neighbours.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

UNITS = [("km", 1000000), ("m", 1000), ("cm", 10), ("mm", 1)]
FACTORS = [UNITS[i][1] // UNITS[i + 1][1] for i in range(3)]
assert FACTORS == [1000, 100, 10]
W, H, DX, DY = 1.6, 0.8, 2.8, 1.1


@figure("s6-metric-ladder", size=(WIDE, 2.4), alt="A staircase of the units km, m, cm and mm. Going down a step, multiply by 1000, 100 and 10. Going up a step, divide by the same numbers.")
def ladder(c):
    kid(c)
    for i, (u, _) in enumerate(UNITS):
        x, y = i * DX, -i * DY
        rect(c, x, y, x + W, y + H, fill=LIGHT)
        c.label((x + W / 2, y + H / 2), r"\text{" + u + "}", pos="center")
    for i, f in enumerate(FACTORS):
        x, y = i * DX, -i * DY
        c.path([(x + W + 0.1, y + H * 0.65), (x + DX + W * 0.35, y + H * 0.65), (x + DX + W * 0.35, y - DY + H + 0.08)],
               color="accent", width=1.0, arrow="->")
        c.label((x + W + 0.55, y + H * 0.65), r"\times " + str(f), pos="above", color="accent", size="normalsize")
        c.path([(x + DX - 0.1, y - DY + H * 0.3), (x + W * 0.65, y - DY + H * 0.3), (x + W * 0.65, y - 0.08)],
               color="muted", width=1.0, arrow="->")
        c.label((x + DX - 0.6, y - DY + H * 0.3), r"\div " + str(f), pos="below", color="muted", size="normalsize")
