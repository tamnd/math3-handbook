"""S4, Chapter 2, fig:s4-grp-periods. A place value chart for 245 368 107 with nine places in three groups of three.
Over the groups are their names: millions, thousands and ones. Each group has its own hundreds (H), tens (T) and
ones (O).

Method: the digits come from str(245368107); the chart puts a gap after every three places from the right, and the
code checks that the groups of the chart are groups(245368107).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import chart, groups  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

N = 245368107
assert groups(N) == ["245", "368", "107"]
HEADS = ["H", "T", "O"] * 3


@figure("s4-grp-periods", size=(FULL, 1.75), alt="A place value chart for 245 368 107. The nine places are in three groups named millions, thousands and ones, and each group has the places H, T and O.")
def periods(c):
    kid(c)
    chart(c, str(N), HEADS, cw=1.3, ch=0.85, hh=0.55, gap=0.4, names=["millions", "thousands", "ones"],
          size="Large", head_size="normalsize", nh=0.6)
