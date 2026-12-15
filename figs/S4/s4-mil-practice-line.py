"""S4, Chapter 1, fig:s4-mil-practice-line. Number lines for the exercises: the top line goes from 0 to 10 000 with
a tick at each thousand and short ticks at each 500, and arrows A, B and C at 3000, 6500 and 9500; the bottom line
goes from 0 to 1 000 000 with a tick at each hundred thousand, and arrows D and E at 200 000 and 750 000.

Method: the arrows stand at the answers of the exercise; the code checks that each one is on a tick or halfway
between two ticks of its line.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import line  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

TOP = {"A": 3000, "B": 6500, "C": 9500}
LOW = {"D": 200_000, "E": 750_000}
assert all(v % 500 == 0 for v in TOP.values()) and all(v % 50_000 == 0 for v in LOW.values())
LEN = 10.0


@figure("s4-mil-practice-line", size=(FULL, 2.0), alt="Two number lines. The top line goes from 0 to 10 000 with arrows A, B and C. The bottom line goes from 0 to 1 000 000 with arrows D and E. Only the ends of each line have numbers.")
def practice_line(c):
    kid(c)
    for y, (a, b, step, small, marks) in ((0.0, (0, 10_000, 1000, 500, TOP)), (-1.9, (0, 1_000_000, 100_000, None, LOW))):
        X = line(c, a, b, step, LEN / (b - a), y=y, small=small, labels=False)
        c.label((X(a), y - 0.2), "0", pos="below", size="small", gap=1.5)
        c.label((X(b), y - 0.2), "$10\\,000$" if b == 10_000 else "$1\\,000\\,000$", pos="below", size="small",
                gap=1.5)
        for name, v in marks.items():
            c.arrow((X(v), y + 0.75), (X(v), y + 0.2), color="accent", width=0.8)
            c.text((X(v), y + 0.95), name, pos="center", size="normalsize")
