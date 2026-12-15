"""S4, Chapter 10, fig:kgl-dials. Two kitchen scales. (a) A dial from 0 to 1000 g with a tick at each 50 g and a
number at each 200 g; the pointer shows 650 g. (b) A dial from 0 to 3 kg with a tick at each 100 g and a number at
each kilogram; the pointer shows 1 kg 400 g, which is 1400 g.

Method: each dial is drawn from grams (dial() in s4kit_kgl); the code checks that one step of (a) is 50 g, one step of
(b) is 100 g, and that 1400 g is 1 kg and 400 g.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import dial  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

A_READ, B_READ = 650, 1400
assert 200 // 4 == 50 and 1000 // 10 == 100
assert divmod(B_READ, 1000) == (1, 400)


@figure("s4-kgl-dials", size=(WIDE, 2.3), panels=2, alt="Two kitchen scales. The first counts to 1000 grams with a mark every 50 grams and points at 650 grams. The second counts to 3 kilograms with a mark every 100 grams and points at 1 kilogram 400 grams.")
def dials(a, b):
    kid(a)
    kid(b)
    dial(a, 1000, 50, 200, A_READ, R=1.45, size="footnotesize")
    a.text((0.0, 0.45), "g", size="normalsize")
    a.caption = "grams"
    dial(b, 3000, 100, 1000, B_READ, R=1.45, name=lambda g: f"{g // 1000}\\ \\text{{kg}}", sweep=270)
    b.caption = "kilograms and grams"
