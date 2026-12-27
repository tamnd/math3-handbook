"""S1, Chapter 7, fig:line-to-20. The number line from 0 to 20. From 10, three steps to the right reach 13.

Method: each whole number n sits at n steps from 0; the three hops start at 10 and their end is computed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

STEP = 0.62


ALT = ("A number line from 0 to 20 with dots at 10 and 20. Three jumps of one step go from 10 to 13. A bracket "
       "under the line marks the numbers from 11 to 19.")


@figure("s1-line-to-20", alt=ALT)
def tikz(_canvas) -> str:
    o = number_line(0, 0, 0, 20, STEP, size="\\normalsize", highlight=(10, 20))
    for k in range(3):
        o += hop(nl_x(0, 0, 10 + k, STEP), nl_x(0, 0, 11 + k, STEP), 0.12, 0.55, str(k + 1))
    x11, x19 = nl_x(0, 0, 11, STEP), nl_x(0, 0, 19, STEP)
    o += f"\\draw[muted,line width=0.8pt] {pt(x11, -0.85)} -- {pt(x11, -0.95)} -- {pt(x19, -0.95)} -- {pt(x19, -0.85)};\n"
    o += text((x11 + x19) / 2, -1.25, "11 to 19", "\\small", sans=True, color="muted")
    return scaled(o, SCALE)
