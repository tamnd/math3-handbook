"""S5, front matter, fig:ready-line. A number line from 0 to 10 with a tick at each whole number; only 0 and 10 are
written, and a dot sits on 6 (question 7 of "Are you ready?").
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

AT = 6


@figure("s5-ready-line", size=(WIDE, 0.8), alt="A number line from 0 to 10 with a dot on the sixth tick.")
def ready_line(c):
    kid(c)
    c.path([(-0.2, 0), (10.5, 0)], color="ink", width=0.7, arrow="->")
    for k in range(11):
        c.segment((k, -0.17), (k, 0.17), color="ink", width=0.8)
    for k in (0, 10):
        c.label((k, -0.2), str(k), pos="below", gap=1.0)
    dot(c, AT)
