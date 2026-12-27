"""S1, Chapter 4, fig:under-the-cup. (a) 7 counters. (b) A cup hides some of them; 3 are still seen. (c) Lift the cup: 4 were under it.

Method: the 7 counters sit in a row; in (b) the cup covers the last 4 places; the seen and the hidden counters are checked to make 7.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N, SEEN = 7, 3
STEP = 0.55


ALT = ("Three pictures of one row of counters. (a) 7 dark counters. (b) 3 dark counters, and a cup over the rest "
       "of the row. (c) The cup is gone: 3 dark counters and 4 white counters.")


@figure("s1-under-the-cup", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for p, x0 in enumerate((0.0, 4.6, 9.2)):
        places = [(x0 + 0.3 + k * STEP, 0.4) for k in range(N)]
        check_count("counters", len(places), N)
        for k, (x, y) in enumerate(places):
            if p == 1 and k >= SEEN:
                continue
            o += counter(x, y, 0.22, 1 if (p != 2 or k < SEEN) else 2)
        if p == 1:
            hidden = places[SEEN:]
            check_count("counters under the cup", len(hidden), N - SEEN)
            xa, xb = hidden[0][0] - 0.35, hidden[-1][0] + 0.35
            o += (f"\\fill[accent!35,draw=ink,{LINE},line join=round] {pt(xa, 0.05)} -- {pt(xb, 0.05)} -- "
                  f"{pt(xb - 0.25, 1.4)} -- {pt(xa + 0.25, 1.4)} -- cycle;\n")
        o += text(x0 + 0.3 + 3 * STEP, -0.4, f"({'abc'[p]})", "\\large")
    return scaled(o, SCALE)
