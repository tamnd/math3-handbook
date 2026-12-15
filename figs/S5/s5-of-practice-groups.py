"""S5, Chapter 8, fig:of-practice-groups. Pictures for the exercises: (a) 15 counters in 5 equal columns of 3,
(b) 20 counters in 4 equal rows of 5, (c) 18 counters in 6 equal columns of 3.

Method: the program checks that each picture has equal groups: 5 x 3 = 15, 4 x 5 = 20 and 6 x 3 = 18.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import counters, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PICS = [(5, 3, "cols"), (4, 5, "rows"), (6, 3, "cols")]
assert [g * e for g, e, _ in PICS] == [15, 20, 18]
S = 0.6


def groups(c, g, e, how):
    for i in range(g):
        if how == "cols":
            x, y = i * (S + 0.15), 0
            counters(c, e, 0, at=(x, y), cols=1, step=S, r=0.22)
            rect(c, x - 0.3, -(e - 1) * S - 0.3, x + 0.3, 0.3, fill=None, width=0.5, dash="dashed")
        else:
            x, y = 0, -i * (S + 0.15)
            counters(c, e, 0, at=(x, y), cols=e, step=S, r=0.22)
            rect(c, -0.3, y - 0.3, (e - 1) * S + 0.3, y + 0.3, fill=None, width=0.5, dash="dashed")


@figure("s5-of-practice-groups", size=(FULL, 2.0), panels=3, share=True, alt="Three groups of counters in dashed boxes: 15 counters in 5 columns of 3, 20 counters in 4 rows of 5, and 18 counters in 6 columns of 3.")
def practice_groups(a, b, c):
    for k, (g, e, how) in zip((a, b, c), PICS):
        kid(k)
        groups(k, g, e, how)
        k.caption = ""
