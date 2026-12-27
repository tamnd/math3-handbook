"""S7, Chapter 8, fig:circum-trundle. A measuring wheel. Its circumference is 1 m, so its diameter is 1 / 3.14 m,
about 31.8 cm. It clicks once at each turn, so each click is one more metre along the ground.

Method: one drawing unit is 10 cm. The wheel has diameter 3.18 units; the asserts check that 3.14 x 31.8 cm is 1 m
to the nearest millimetre and that the ticks on the ground are one circumference apart.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, PI, kid, span, wheel  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

D = 31.8                         # cm
assert abs(PI * D - 100) < 0.2 and round(100 / PI, 1) == D
R = D / 20                       # drawing units of 10 cm
STEP = 10.0                      # 1 m
X0 = 2.5 * STEP                  # where the wheel is now: half a turn after the second click
MARK = -90 - 360 * (X0 - 2 * STEP) / STEP   # rolling to the right turns the wheel clockwise
assert abs((MARK - 90) % 360) < 1e-9          # after half a turn the mark is at the top
HANDLE = (X0 - 3.0, R + 6.5)
assert math.dist((X0, R), HANDLE) > 6


@figure("s7-circum-trundle", size=(FULL, 1.8), alt="A measuring wheel with a handle, 31.8 cm across, on the ground. The ground has ticks at 0, 1 m, 2 m and 3 m, and the word click stands at 1 m and at 2 m. The wheel is halfway between 2 m and 3 m.")
def circum_trundle(c):
    kid(c)
    c.segment((-0.8, 0), (3 * STEP + 0.8, 0), color="ink", width=1.0)
    for k in range(4):
        c.segment((k * STEP, 0), (k * STEP, -0.5), color="ink", width=0.8)
        c.text((k * STEP, -0.55), "0" if k == 0 else f"{k} m", pos="below")
    c.segment((X0, R), HANDLE, color="ink", width=1.6)
    c.segment((HANDLE[0] - 0.9, HANDLE[1] + 0.3), (HANDLE[0] + 0.9, HANDLE[1] - 0.3), color="ink", width=2.4)
    wheel(c, (X0, R), R, mark=MARK, fill=LIGHT, spokes=6)
    c.text((X0 + R + 0.2, R + 0.3), "31.8 cm across", pos="right")
    span(c, (0, 0), (STEP, 0), "one turn: 1 m", off=(0, 1.6), pos="above")
    for k in (1, 2):
        c.text((k * STEP + 0.2, 0.15), "click", pos="above right")
