"""S4, Chapter 1, fig:s4-mil-jumps. Counting on in thousands past ten thousand: hops of 1000 from 7400 give 8400,
9400 and 10 400. Only the thousands digit (and then the ten thousands) changes; 400 stays.

Method: the stops are 7400 + 1000 k for k = 0 to 3; the code checks that each stop ends in 400 and that the last
stop is 10 400.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import hop, line, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

STOPS = [7400 + 1000 * k for k in range(4)]
assert all(s % 1000 == 400 for s in STOPS) and STOPS[-1] == 10_400
A, B = 7000, 11_000
SCALE = 10.0 / (B - A)


@figure("s4-mil-jumps", size=(FULL, 1.9), alt="A number line from 7000 to 11 000 with ticks at each thousand and short ticks at each hundred. Three hops of 1000 go from 7400 to 8400, to 9400 and to 10 400.")
def jumps(c):
    kid(c)
    X = line(c, A, B, 1000, SCALE, small=100, size="small")
    for s, t in zip(STOPS, STOPS[1:]):
        hop(c, X(s), X(t), label="$+1000$", height=0.55)
    for s in STOPS:
        c.circle((X(s), 0.0), 0.09, color="ink", width=0.6, fill="accent")
        c.label((X(s), -0.75), f"${tex(s)}$", pos="below", size="normalsize", color="accent", gap=1.0)
