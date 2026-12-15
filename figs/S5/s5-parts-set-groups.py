"""S5, Chapter 1, fig:parts-set-groups. Parts of a set: (a) 4 counters, 3 full and 1 ring; (b) 12 counters in 4
equal groups of 3, each group in a dashed box, and the counters of the first group full.

Method: the program checks that the 4 groups have the same number of counters, so each group is 1/4 of the set.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import counters, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

GROUPS, EACH = 4, 3
assert GROUPS * EACH == 12
STEP = 0.75


@figure("s5-parts-set-groups", size=(FULL, 1.7), panels=2, ratios=(1, 1.9), share=True, alt="Left: four counters, three full and one empty. Right: twelve counters in four dashed boxes of three; the three counters in the first box are full.")
def set_groups(a, b):
    for k in (a, b):
        kid(k)
    counters(a, 4, 3, at=(0, 0), cols=2, step=STEP)
    a.caption = ""
    for g in range(GROUPS):
        x = g * 1.0
        counters(b, EACH, EACH if g == 0 else 0, at=(x, 0), cols=1, step=0.6)
        rect(b, x - 0.38, -2 * 0.6 - 0.38, x + 0.38, 0.38, fill=None, width=0.6, dash="dashed")
    b.caption = ""
