"""S4, Chapter 2, fig:s4-grp-order. Four towns on a number line from 40 000 to 60 000, with a tick at each 1000:
town A has 45 230 people, B has 54 320, C has 45 032 and D has 50 400. From left to right the towns are C, A, D, B.

Method: the points are placed at their numbers; the code sorts the towns by their numbers and checks the order C, A,
D, B, which the text finds by comparing the digits.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import line_with_ticks  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

TOWNS = {"A": 45230, "B": 54320, "C": 45032, "D": 50400}
assert "".join(sorted(TOWNS, key=TOWNS.get)) == "CADB"
SC = 12.5 / 20000


@figure("s4-grp-order", size=(FULL, 1.4), alt="A number line from 40 000 to 60 000 with four points: C at 45 032, A at 45 230, D at 50 400 and B at 54 320.")
def order(c):
    kid(c)
    X = line_with_ticks(c, 40000, 60000, SC, 1000, every=5, size="normalsize")
    for name, v in TOWNS.items():
        c.circle((X(v), 0), 0.1, color=None, fill="accent")
        up = 0.55 if name != "C" else 0.55
        dx = -0.12 if name == "C" else (0.12 if name == "A" else 0)
        c.label((X(v) + dx, up - 0.25), name, pos="above", size="large", color="accent", gap=1.0)
    c.path([(X(40000) - 0.3, -0.9), (X(60000) + 0.5, 1.0)], color=None)
