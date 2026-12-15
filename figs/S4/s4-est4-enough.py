"""S4, Chapter 11, fig:s4-est4-enough. Deciding with an estimate: (a) 19 tickets at 48 cost less than
20 x 50 = 1000, so 1000 is enough; (b) 7 classes of 62 children are more than 7 x 60 = 420, so 400 seats are not
enough.

Method: bars to scale (one unit as 0.004 in) for the estimate, the exact amount and the limit; the code checks
19 x 48 = 912 <= 1000 and 7 x 62 = 434 >= 420 > 400.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import FILL, LIGHT, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

assert 19 * 48 == 912 <= 20 * 50 == 1000 and 7 * 62 == 434 >= 7 * 60 == 420 > 400
U = 0.0045
H = 0.32


def bars(c, rows, limit, limit_label):
    for k, (v, text, fill) in enumerate(rows):
        y = -k * (H + 0.18)
        rect(c, 0, y, v * U, y + H, fill=fill)
        c.label((0, y + H / 2), text, pos="left", size="small", gap=1.5)
    top, bottom = H + 0.12, -(len(rows) - 1) * (H + 0.18) - 0.12
    c.segment((limit * U, bottom), (limit * U, top), color="accent", width=1.2, dash="dashed")
    c.label((limit * U, top), limit_label, pos="above", size="small", color="accent", gap=1, math=False)


@figure("s4-est4-enough", size=(FULL, 1.9), panels=2, ratios=(1, 1), share=True, alt="Two bar pictures with a dashed line for the limit. In the first, the bar for 19 times 48 is shorter than the bar for 20 times 50, which ends at the line for 1000. In the second, the bar for 7 times 60 already goes past the line for 400 seats, and the bar for 7 times 62 is longer still.")
def enough(a, b):
    kid(a)
    bars(a, [(1000, "20 \\times 50", LIGHT), (912, "19 \\times 48", FILL)], 1000, "1000")
    a.caption = "enough money"
    kid(b)
    bars(b, [(420, "7 \\times 60", LIGHT), (434, "7 \\times 62", FILL)], 400, "400 seats")
    b.caption = "not enough seats"
