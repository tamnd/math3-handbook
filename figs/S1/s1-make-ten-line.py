"""S1, Chapter 7, fig:make-ten-line. 8 + 5 on the number line: a jump of 2 from 8 to 10, and a jump of 3 from 10 to 13.

Method: the first jump is 10 - 8 = 2 and the second jump is the rest of 5; the end is computed as 13.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 8, 5
STEP = 0.62


ALT = ("A number line from 0 to 20 with dots at 8, 10 and 13. A jump of 2 goes from 8 to 10, and a jump of 3 goes "
       "from 10 to 13.")


@figure("s1-make-ten-line", alt=ALT)
def tikz(_canvas) -> str:
    o = number_line(0, 0, 0, 20, STEP, size="\\normalsize", highlight=(A, 10, A + B))
    first = 10 - A
    o += hop(nl_x(0, 0, A, STEP), nl_x(0, 0, 10, STEP), 0.12, 0.7, f"${first}$", size="\\Large")
    o += hop(nl_x(0, 0, 10, STEP), nl_x(0, 0, A + B, STEP), 0.12, 0.9, f"${B - first}$", size="\\Large")
    assert A + first + (B - first) == 13
    return scaled(o, SCALE)
