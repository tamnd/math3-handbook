"""S4, Chapter 11, fig:s4-est4-quotient. Estimating 936 / 6 on a line of the multiples of 6 hundreds: 6 x 100 = 600
and 6 x 200 = 1200, and 936 lies between them, so 936 / 6 is between 100 and 200. Near 936 is 900 = 6 x 150.

Method: the line goes from 0 to 1200 with ticks every 100; the code checks 600 <= 936 < 1200, 6 x 150 = 900 and
936 / 6 = 156.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import dot, line  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

assert 6 * 100 <= 936 < 6 * 200 and 6 * 150 == 900 and 936 // 6 == 156 and 936 % 6 == 0


@figure("s4-est4-quotient", size=(FULL, 1.5), alt="A number line from 0 to 1200 with ticks every 100. Under 600 it says 6 times 100, and under 1200 it says 6 times 200. A dot at 936 lies between them. A hollow dot at 900 says 6 times 150.")
def quotient(c):
    kid(c)
    X = line(c, 0, 1200, 100, 10.0 / 1200, size="small", fmt=str)
    for v, t in ((600, "6 \\times 100"), (1200, "6 \\times 200")):
        c.label((X(v), -0.62), t, pos="below", size="small", color="accent", gap=1)
    dot(c, X(900), 0.0, hollow=True)
    c.label((X(900) - 0.05, 0.12), "6 \\times 150 = 900", pos="above left", size="small", gap=1)
    dot(c, X(936), 0.0)
    c.label((X(936) + 0.05, 0.12), "936", pos="above right", size="small", gap=1)
