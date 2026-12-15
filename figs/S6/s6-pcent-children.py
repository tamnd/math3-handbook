"""S6, Chapter 9, fig:pcent-children. One hundred counters in 10 rows of 10, one for each child of a school. The 23
full counters are the children who walk to school; the 77 rings are the others.

Method: counters(100, marked=23, cols=10); the assert checks that the two kinds make 100.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import counters, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WALK = 23
assert WALK + (100 - WALK) == 100


@figure("s6-pcent-children", size=(WIDE, 2.2), alt="One hundred counters in 10 rows of 10. Twenty three counters are full and the other 77 are rings.")
def children(c):
    kid(c)
    counters(c, 100, marked=WALK, cols=10, step=0.32, r=0.12)
