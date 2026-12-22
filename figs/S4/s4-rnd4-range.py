"""S4, Chapter 3, fig:s4-rnd4-range. Which whole numbers round to 4400 to the nearest hundred? On the line from 4300
to 4500, with a tick at each 10, a band runs from 4350 (full dot) to 4449 (full dot), with 4449 named above the line.
The next number, 4450, rounds to 4500. The numbers 4349 and below round to 4300.

Method: the code lists all n from 4000 to 4999 with rnd(n, 100) = 4400 and checks that they are 4350 to 4449, 100
numbers.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import LIGHT, line_with_ticks, rnd, tex  # noqa: E402

from mhb.figlib import FILL, FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

HIT = [n for n in range(4000, 5000) if rnd(n, 100) == 4400]
LO, HI = HIT[0], HIT[-1]
assert (LO, HI, len(HIT)) == (4350, 4449, 100)
SC = 12.5 / 200


@figure("s4-rnd4-range", size=(FULL, 1.8), alt="A number line from 4300 to 4500. A shaded band runs from 4350 to 4449, with full dots at both ends: these numbers round to 4400. The next number, 4450, rounds to 4500.")
def range_(c):
    kid(c)
    X = line_with_ticks(c, 4300, 4500, SC, 10, every=5, size="normalsize", arrows="")
    band = [(X(LO), -0.12), (X(HI), -0.12), (X(HI), 0.12), (X(LO), 0.12)]
    c.polygon(band, color=None, fill=LIGHT, layer=FILL)    # under the line, so the line shows through
    c.polygon(band, color="accent", width=0.6)
    for v in (LO, HI):
        c.circle((X(v), 0), 0.1, color=None, fill="accent")
    c.label((X(HI), 0.2), tex(HI), pos="above", size="normalsize", color="accent", gap=1.0)
    c.brace((X(LO), 1.0), (X(HI), 1.0), "these round to 4400", math=False, size="normalsize")
