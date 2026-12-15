"""S4, Chapter 3, fig:s4-rnd4-thousand. The number 24 873 on the number line from 24 000 to 25 000, with a tick at
each 100. The middle, 24 500, is dashed. 24 873 is past the middle: it is 873 from 24 000 and 127 from 25 000, so to
the nearest thousand it rounds to 25 000.

Method: round_line() of the kit; the code checks the rounding with rnd() and that the hundreds digit, 8, is 5 or
more.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import rnd, round_line  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 24873
assert rnd(N, 1000) == 25000 and (N // 100) % 10 == 8 and (N - 24000, 25000 - N) == (873, 127)


@figure("s4-rnd4-thousand", size=(FULL, 1.7), alt="A number line from 24 000 to 25 000 with a tick at each hundred. The point 24 873 is past the dashed middle 24 500. It is 873 from 24 000 and 127 from 25 000.")
def thousand(c):
    kid(c)
    round_line(c, N, 1000, length=12.5)
