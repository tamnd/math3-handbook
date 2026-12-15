"""S4, Chapter 3, fig:s4-rnd4-big. Three number lines for bigger places. (a) 24 873 between 20 000 and 30 000: it is
4873 from 20 000 and 5127 from 30 000, so to the nearest ten thousand it rounds to 20 000. (b) 658 300 between
600 000 and 700 000: it is 58 300 from 600 000 and 41 700 from 700 000, so to the nearest hundred thousand it rounds
to 700 000. (c) 3 040 500 between 3 000 000 and 4 000 000: to the nearest million it rounds to 3 000 000.

Method: round_line() of the kit for each line; the code checks each rounding with rnd() and the distances.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_rnd4 import rnd, round_line  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

CASES = [(24873, 10000, 20000), (658300, 100000, 700000), (3040500, 1000000, 3000000)]
for n, u, r in CASES:
    assert rnd(n, u) == r
assert (24873 - 20000, 30000 - 24873) == (4873, 5127)
assert (658300 - 600000, 700000 - 658300) == (58300, 41700)


@figure("s4-rnd4-big", size=(FULL, 3.6), alt="Three number lines. 24 873 between 20 000 and 30 000 is nearer to 20 000. 658 300 between 600 000 and 700 000 is nearer to 700 000. 3 040 500 between 3 000 000 and 4 000 000 is nearer to 3 000 000.")
def big(c):
    kid(c)
    for k, (n, u, r) in enumerate(CASES):
        y = -3.0 * k
        c.text((0, y + 0.9), f"({'abc'[k]})", pos="right", size="large")
        round_line(c, n, u, y=y, x0=1.0, length=12.0)
