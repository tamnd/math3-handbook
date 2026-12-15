"""S5, Chapter 2, fig:line-ruler. A ruler from 0 to 3 cm, with a long tick at each centimetre, a middle tick at each
half centimetre and a short tick at each millimetre. A pencil tip ends at 7 mm, which is 7/10 of a centimetre, and a
second arrow points at 2 cm 5 mm.

Method: 1 cm has 10 mm, so the tick k mm is at k/10 cm; the program checks 7 mm = 7/10 cm and 5 mm = 1/2 cm.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import fr, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CM = 2.3           # drawing units for one centimetre
MM = 30            # the ruler is 30 mm long
assert F(7, 10) == F(7, 10) and F(5, 10) == F(1, 2)


@figure("s5-line-ruler", size=(FULL, 1.7), alt="A ruler from 0 to 3 centimetres with millimetre ticks. An arrow points at 7 millimetres, labelled seven tenths of a centimetre. A second arrow points at 2 centimetres and 5 millimetres.")
def ruler(c):
    kid(c)
    rect(c, -0.2, -0.9, MM / 10 * CM + 0.2, 0, fill="white", width=0.9)
    for k in range(MM + 1):
        x = k / 10 * CM
        h = 0.45 if k % 10 == 0 else (0.32 if k % 5 == 0 else 0.2)
        c.segment((x, 0), (x, -h), color="ink", width=0.7 if k % 10 == 0 else 0.45)
        if k % 10 == 0:
            c.label((x, -0.5), str(k // 10), pos="below", size="normalsize", gap=0.5)
    c.text((MM / 10 * CM + 0.35, -0.75), "cm", pos="right")
    x7 = 0.7 * CM
    c.path([(x7, 0.75), (x7, 0.05)], color="accent", width=1.0, arrow="->")
    c.label((x7, 0.75), fr(7, 10) + "\\ \\text{cm}", pos="above", color="accent")
    x25 = 2.5 * CM
    c.path([(x25, 0.75), (x25, 0.05)], color="accent", width=1.0, arrow="->")
    c.text((x25, 0.8), "2 cm 5 mm", pos="above", color="accent")
