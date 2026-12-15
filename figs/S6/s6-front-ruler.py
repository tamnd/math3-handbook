"""S6, front matter, fig:s6-front-ruler. A ruler from 0 to 10 cm with a long tick at each centimetre, a middle tick at
each half centimetre and a short tick at each millimetre. A pencil above it is 7.3 cm long, and a brace shows that 1 cm
is 10 mm.

Method: the ticks run over the 101 millimetres from 0 to 100; the length of each tick comes from the remainder of the
millimetre count on division by 10 and by 5. The end of the pencil sits at 73 mm.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

U = 0.9  # drawing units for 1 cm
PENCIL_MM = 73
assert PENCIL_MM % 10 == 3


@figure("s6-front-ruler", size=(WIDE, 1.6), alt="A ruler from 0 to 10 centimetres with millimetre ticks. A pencil above it reaches from 0 to 7.3 centimetres. A brace shows that 1 centimetre is 10 millimetres.")
def front_ruler(c):
    kid(c)
    rect(c, -0.3, -1.0, 10 * U + 0.3, 0.0, fill=LIGHT)
    for mm in range(101):
        h = 0.45 if mm % 10 == 0 else (0.3 if mm % 5 == 0 else 0.18)
        c.segment((mm * U / 10, 0.0), (mm * U / 10, -h), color="ink", width=0.8 if mm % 10 == 0 else 0.4)
        if mm % 10 == 0:
            c.label((mm * U / 10, -0.5), str(mm // 10), pos="below", size="normalsize", gap=0.5)
    c.text((10 * U + 0.4, -0.5), "cm", pos="right", size="normalsize")
    L = PENCIL_MM * U / 10
    c.polygon([(0, 0.25), (L - 0.35, 0.25), (L, 0.45), (L - 0.35, 0.65), (0, 0.65)], fill="white", color="ink",
              width=0.8)
    c.label((L, 0.45), "7.3\\ \\text{cm}", pos="right")
    c.brace((U, -1.1), (0, -1.1), "1\\ \\text{cm} = 10\\ \\text{mm}")
