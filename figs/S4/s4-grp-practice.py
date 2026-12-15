"""S4, Chapter 2, fig:s4-grp-practice. Three place value charts for the exercises, each with nine places in three
groups (millions, thousands, ones): (a) 60 708, (b) 4 500 090, (c) 12 003 400.

Method: the digits come from str(n), padded on the left to nine places; the code checks the groups of each number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import chart, groups  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

NS = [60708, 4500090, 12003400]
assert [groups(n) for n in NS] == [["60", "708"], ["4", "500", "090"], ["12", "003", "400"]]
HEADS = ["H", "T", "O"] * 3


@figure("s4-grp-practice", size=(FULL, 3.2), alt="Three place value charts with nine places in the groups millions, thousands and ones. They hold 60 708, then 4 500 090, then 12 003 400.")
def practice(c):
    kid(c)
    for k, n in enumerate(NS):
        y = -2.25 * k
        c.text((0, y + 0.8), f"({'abc'[k]})", pos="right", size="large")
        chart(c, str(n).rjust(9), HEADS, at=(1.1, y), cw=1.3, ch=0.75, hh=0.5, gap=0.35,
              names=["millions", "thousands", "ones"], size="Large", head_size="normalsize", nh=0.5)
