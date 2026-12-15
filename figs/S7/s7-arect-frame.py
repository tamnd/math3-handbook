"""S7, Chapter 6, fig:arect-frame. A lawn 8 m by 5 m with a path 1 m wide all round it. The outside of the path is
8 + 1 + 1 = 10 m by 5 + 1 + 1 = 7 m, so the path is 10 x 7 - 8 x 5 = 70 - 40 = 30 m².

Method: the lawn is the outer rectangle shrunk by 1 m on each side; the asserts check the sizes and the area.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, SHADE, area, dim, kid, rect  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

P = 1
LAWN = rect(P, P, 8, 5)
OUT = rect(0, 0, 8 + 2 * P, 5 + 2 * P)
assert OUT[2] == (10, 7)
assert area(OUT) - area(LAWN) == 30


@figure("s7-arect-frame", size=(WIDE, 1.55), alt="A lawn 8 m long and 5 m wide, with a path 1 m wide all round it. The path is shaded darker than the lawn.")
def arect_frame(c):
    kid(c)
    c.polygon(OUT, fill=SHADE, width=0.9)
    c.polygon(LAWN, fill=LIGHT, width=0.9)
    c.text((5, 3.5), "lawn")
    c.text((5, 0.5), "path")
    dim(c, (P, P), (P + 8, P), "8 m", "above")
    dim(c, (P + 8, P), (P + 8, P + 5), "5 m", "left")
    c.path([(10.4, 6), (10.4, 7)], arrow="<->", width=0.5)
    c.segment((10, 6), (10.6, 6), color="muted", width=0.4, dash="dotted")
    dim(c, (10.4, 6), (10.4, 7), "1 m", "right")
