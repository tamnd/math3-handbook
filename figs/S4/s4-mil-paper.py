"""S4, Chapter 1, fig:s4-mil-paper. A pile of paper as a ruler for big numbers: (a) one pack of 500 sheets is about
5 cm thick; (b) 20 packs, 10 000 sheets, make a pile about 1 m high, and Kim stands next to it.

Method: the thickness of a sheet is taken as 1/10 mm, so 500 sheets are 50 mm = 5 cm and 10 000 sheets are
1000 mm = 1 m. The code checks these sums in whole millimetres times 10 (so no fractions).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import box, child  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

TENTHS_MM = 1                   # one sheet, in tenths of a millimetre
PACK = 500
assert PACK * TENTHS_MM == 50 * 10              # 50 mm = 5 cm
PACKS = 20
assert PACKS * PACK == 10_000 and PACKS * PACK * TENTHS_MM == 1000 * 10     # 1000 mm = 1 m
UNIT = 2.0                      # canvas units in 1 m
PW, PD = 0.42, 0.3              # a pack on the page, at the scale of (b)
PH = UNIT * 0.05                # 5 cm


@figure("s4-mil-paper", size=(FULL * 0.85, 2.6), panels=2, ratios=(1, 1.6), share=False, alt="One pack of 500 sheets of paper, about 5 cm thick. A pile of 20 packs, 10 000 sheets, about 1 m high, with Kim standing next to it.")
def paper(a, b):
    kid(a)
    kid(b)
    box(a, 0.0, 0.0, 2.1, 0.5, 1.2, fill="white")
    a.text((1.05, 0.25), "500 sheets", pos="center", size="normalsize")
    a.segment((2.1 + 0.6 + 0.15, 0.36), (2.1 + 0.6 + 0.15, 0.36 + 0.5), color="ink", width=0.6)
    a.text((2.1 + 0.6 + 0.3, 0.61), "5 cm", pos="right", size="normalsize")
    a.caption = "one pack"
    for k in range(PACKS):
        box(b, 0.0, k * PH, PW, PH, PD, fill="white")
    b.segment((-0.2, 0.0), (-0.2, PACKS * PH), color="ink", width=0.6)
    b.text((-0.3, PACKS * PH / 2), "1 m", pos="left", size="normalsize")
    b.text((PW / 2 + 0.1, PACKS * PH + 0.45), "$10\\,000$ sheets", pos="center", size="normalsize")
    child(b, 1.6, 0.0, "Kim", s=1.3 * UNIT / 1.17)
    b.caption = "20 packs"
