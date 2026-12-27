"""S4, Chapter 6, fig:s4-ldiv-cycle. The four steps of a long division in a ring: divide, multiply, subtract, bring
down the next digit, and then divide again. An arrow leaves the ring when no digit is left to bring down.

Method: four boxes on a row with arrows between them, and an arrow back from the last box to the first; nothing is
computed.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ldiv import LIGHT, MID  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

STEPS = ["divide", "multiply", "subtract", "bring down"]
assert len(STEPS) == 4


@figure("s4-ldiv-cycle", size=(FULL, 1.3), alt="Four boxes in a row with arrows from each to the next: divide, multiply, subtract, bring down. A long arrow under the row goes from bring down back to divide, with the words next digit. Another arrow goes up from bring down to the words no digit left: stop.")
def cycle(c):
    kid(c)
    w, h, g = 1.25, 0.5, 0.45
    for i, s in enumerate(STEPS):
        x = i * (w + g)
        c.rounded_rect(x, 0, x + w, h, 0.1, color="ink", width=0.7, fill=MID if i == 0 else LIGHT)
        c.text((x + w / 2, h / 2), s, size="normalsize")
        if i < 3:
            c.arrow((x + w + 0.05, h / 2), (x + w + g - 0.05, h / 2), color="ink", width=0.8)
    xe = 3 * (w + g) + w / 2
    c.path([(xe, -0.05), (xe, -0.4), (w / 2, -0.4), (w / 2, -0.05)], color="ink", width=0.8, arrow="->")
    c.text(((xe + w / 2) / 2, -0.6), "next digit", size="small")
    c.arrow((xe, h + 0.05), (xe, h + 0.45), color="ink", width=0.8)
    c.text((xe, h + 0.62), "no digit left: stop", size="small")
