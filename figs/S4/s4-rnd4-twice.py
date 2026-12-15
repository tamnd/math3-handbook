"""S4, Chapter 3, fig:s4-rnd4-twice. Rounding 4349 to the nearest hundred. On the line from 4300 to 4400, 4349 is
one left of the dashed middle 4350: it is 49 from 4300 and 51 from 4400, so it rounds to 4300. Above the line, a
dashed path shows the wrong way: first to 4350 (the nearest ten), then up to 4400.

Method: round_line() of the kit; the code checks that rnd(4349, 100) is 4300 while rounding twice,
rnd(rnd(4349, 10), 100), gives 4400.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import hop, rnd, round_line  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 4349
assert rnd(N, 100) == 4300 and rnd(N, 10) == 4350 and rnd(rnd(N, 10), 100) == 4400


@figure("s4-rnd4-twice", size=(FULL, 2.2), alt="A number line from 4300 to 4400. The point 4349 is one left of the dashed middle 4350. It is 49 from 4300 and 51 from 4400. Above the line a dashed path goes from 4349 to 4350 and on to 4400, marked as the wrong way.")
def twice(c):
    kid(c)
    X = round_line(c, N, 100, length=12.5)
    hop(c, X(4350), X(4400), y=0.75, label="", height=0.8, color="ink", dash="dashed")
    c.text(((X(4350) + X(4400)) / 2, 1.85), "round twice: wrong", size="normalsize")
