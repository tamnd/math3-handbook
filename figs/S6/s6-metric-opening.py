"""S6, Chapter 8, fig:metric-opening. A height scale on a wall from 100 cm to 150 cm with a tick at each centimetre.
A bar slides down to the top of Ben's head at 132 cm. On the right, three children write the same height in three
ways: 1.32 m, 132 cm and 1320 mm.

Method: the scale runs over the whole centimetres from 100 to 150; the long ticks are the multiples of 10. The three
readings all come from HEIGHT_MM with dec(), and an assert checks that they name the same length.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, SHADE, dec, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

HEIGHT_MM = 1320
U = 0.075  # drawing units for 1 cm
M, CM = dec(F(HEIGHT_MM, 1000)), dec(F(HEIGHT_MM, 10))
assert (M, CM) == ("1.32", "132") and F(M) * 1000 == F(CM) * 10 == HEIGHT_MM


@figure("s6-metric-opening", size=(WIDE, 2.6), alt="A height scale from 100 to 150 centimetres with a bar at 132 centimetres. Ben writes 1.32 m, Kim writes 132 cm and Lan writes 1320 mm.")
def opening(c):
    kid(c)

    def Y(cm):
        return (cm - 100) * U

    rect(c, 0, Y(100) - 0.1, 0.9, Y(150) + 0.1, fill=LIGHT)
    for cm in range(100, 151):
        t = 0.45 if cm % 10 == 0 else (0.3 if cm % 5 == 0 else 0.18)
        c.segment((0.9, Y(cm)), (0.9 - t, Y(cm)), color="ink", width=0.8 if cm % 10 == 0 else 0.4)
        if cm % 10 == 0:
            c.label((0, Y(cm)), str(cm), pos="left", size="normalsize", gap=1.5)
    c.text((-0.2, Y(150) + 0.55), "cm", pos="center", size="normalsize")
    h = HEIGHT_MM / 10
    rect(c, 0.9, Y(h) - 0.08, 3.0, Y(h) + 0.08, fill=SHADE)
    c.text((3.15, Y(h)), "top of Ben's head", pos="right", size="normalsize")
    for i, (who, val) in enumerate([("Ben", M + r"\ \text{m}"), ("Kim", CM + r"\ \text{cm}"),
                                    ("Lan", str(HEIGHT_MM) + r"\ \text{mm}")]):
        y = Y(146) - i * 1.05
        rect(c, 6.0, y - 0.38, 9.6, y + 0.38, fill="white")
        c.text((6.15, y), who + ":", pos="right", size="normalsize")
        c.label((8.25, y), val, pos="center")
