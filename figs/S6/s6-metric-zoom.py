"""S6, Chapter 8, fig:metric-zoom. One metre cut into 10 decimetres; the first decimetre, drawn larger, cut into 10
centimetres; the first centimetre, drawn larger again, cut into 10 millimetres. Dashed lines join each shaded part to
its larger copy.

Method: three strips of 10 equal parts with the same drawing length; the shaded first part of each strip is the next
strip. Each step is a tenth, so the millimetre is a thousandth of the metre: an assert checks 10 x 10 x 10 = 1000.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid, strip  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

L, H, GAP = 9.0, 0.6, 1.3
ROWS = [("1 m", "10 dm"), ("1 dm", "10 cm"), ("1 cm", "10 mm")]
assert 10 * 10 * 10 == 1000


@figure("s6-metric-zoom", size=(WIDE, 2.6), alt="A metre cut into 10 decimetres, one decimetre cut into 10 centimetres, and one centimetre cut into 10 millimetres.")
def zoom(c):
    kid(c)
    for i, (whole, parts) in enumerate(ROWS):
        y = -i * (H + GAP)
        strip(c, 10, shade=(0,) if i < 2 else (), at=(0, y), length=L, h=H)
        c.label((-0.15, y + H / 2), r"\text{" + whole + "}", pos="left")
        c.label((L + 0.15, y + H / 2), r"\text{" + parts + "}", pos="right", size="normalsize")
        if i < 2:
            c.segment((0, y), (0, y - GAP), color="muted", width=0.5, dash="dashed")
            c.segment((L / 10, y), (L, y - GAP), color="muted", width=0.5, dash="dashed")
