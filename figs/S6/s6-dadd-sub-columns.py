"""S6, Chapter 4, fig:dadd-sub-columns. 5.2 - 1.75 in columns: 5.2 is written as 5.20 (the 0 in the accent). A tenth
is broken into 10 hundredths (2 tenths become 1, 0 hundredths become 10), then a one is broken into 10 tenths (5 ones
become 4, 1 tenth becomes 11). The difference is 3.45.

Method: dcolumns() with crossed digits for the two breaks; the program checks 10 - 5 = 5, 11 - 7 = 4, 4 - 1 = 3 and
5.2 - 1.75 = 3.45.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_dcol import dcolumns  # noqa: E402

from mhb.figlib import figure  # noqa: E402

assert 10 - 5 == 5 and 11 - 7 == 4 and 4 - 1 == 3
assert dec(F("5.2") - F("1.75")) == "3.45"


@figure("s6-dadd-sub-columns", size=(2.4, 2.3), alt="5.20 minus 1.75 in columns. The 5 is crossed out and becomes 4, the 2 becomes 11 and the 0 becomes 10. The difference is 3.45.")
def sub_columns(c):
    kid(c)
    dcolumns(c, ["5.20", "1.75"], "-", "3.45", cw=0.8, crossed={(0, 0): "4", (0, -1): "11", (0, -2): "10"},
             accent={(0, -2)})
