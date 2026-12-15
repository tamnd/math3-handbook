"""S4, Chapter 8, fig:s4-fmul-hops. The multiples of 6 as hops of 6 on the number line from 0: the hops land on 6,
12, 18, 24, 30 and 36.

Method: the stops are the multiples of 6 up to 36 from the kit; the code checks that each stop is 6 times the number
of hops so far and that the first five are 6, 12, 18, 24 and 30, as in the text.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import multiples  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import jumps, kid  # noqa: E402

STOPS = [0] + multiples(6, 36)
assert STOPS[1:6] == [6, 12, 18, 24, 30] and all(s == 6 * k for k, s in enumerate(STOPS))
U = 0.135


@figure("s4-fmul-hops", size=(WIDE, 1.5), alt="A number line from 0 to 36. Six hops of 6 start at 0 and land on 6, 12, 18, 24, 30 and 36. Each hop has the label plus 6, and the landing places are marked.")
def hops(c):
    kid(c)
    c.number_line(0, 36 * U, step=U, labels=False)
    for k in range(0, 37, 6):
        c.label((k * U, 0), str(k), pos="below", size="normalsize", gap=3)
    jumps(c, [s * U for s in STOPS], labels=["+6"] * (len(STOPS) - 1), height=0.5)
    for s in STOPS[1:]:
        c.point((s * U, 0), color="accent", r=2.2)
