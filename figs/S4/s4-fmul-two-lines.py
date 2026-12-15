"""S4, Chapter 8, fig:s4-fmul-two-lines. Hops of 4 on one number line and hops of 6 on a second line under it, from 0 to 24. Both
kinds of hop land on 12 and on 24: these are the common multiples of 4 and 6 up to 24, and 12 is the first.

Method: the stops are the multiples of 4 and of 6 up to 24 from the kit; the code checks that the numbers in both
lists are 12 and 24 and that the smallest is 12.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_fmul import multiples  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import jumps, kid  # noqa: E402

A, B, TOP = 4, 6, 24
FOURS, SIXES = [0] + multiples(A, TOP), [0] + multiples(B, TOP)
BOTH = sorted(set(FOURS[1:]) & set(SIXES[1:]))
assert BOTH == [12, 24] and min(BOTH) == 12
U = 0.2


@figure("s4-fmul-two-lines", size=(WIDE, 2.4), alt="Two number lines from 0 to 24, one over the other. On the top line, hops of 4 land on 4, 8, 12, 16, 20 and 24. On the bottom line, hops of 6 land on 6, 12, 18 and 24. Dashed lines join 12 on the two lines and 24 on the two lines, because both kinds of hop land there.")
def two_lines(c):
    kid(c)
    for y, stops, step in ((1.45, FOURS, A), (0.0, SIXES, B)):
        c.number_line(0, TOP * U, y=y, step=U, labels=False)
        for k in range(0, TOP + 1, 2):
            c.label((k * U, y), str(k), pos="below", size="footnotesize", gap=2)
        jumps(c, [s * U for s in stops], y=y, labels=[f"+{step}"] * (len(stops) - 1), height=0.45)
        for s in stops[1:]:
            c.point((s * U, y), color="accent", r=2.0)
    for s in BOTH:
        c.segment((s * U, 0.0), (s * U, 1.45 - 0.32), color="ink", width=0.8, dash="dashed")
