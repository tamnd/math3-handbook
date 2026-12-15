"""S7, Chapter 8, fig:circum-string. Measure the circumference of a can with a string. (a) The top of the can, 7.4 cm
across, with a string wound once around it; a mark on the string shows where it meets its start. (b) The same
string pulled straight over a ruler: the mark is at about 23.2 cm.

Method: the can has radius 3.7 (drawing units are centimetres in (a)); the string is drawn as a circle a little
wider than the can, and the asserts check that 3.14 x 7.4 = 23.236, which rounds to the 23.2 on the ruler.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, PI, kid, ruler, span  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

D = 7.4
C = 23.2
assert abs(PI * D - 23.236) < 1e-9 and round(PI * D, 1) == C
assert abs(math.pi * D - C) < 0.05


@figure("s7-circum-string", size=(FULL, 1.8), panels=2, ratios=(1, 3.3), share=False, alt="(a) The round top of a can 7.4 cm across, with a string wound once around it and a mark where the string meets its start. (b) The string pulled straight over a ruler, with the mark at about 23.2 cm.")
def circum_string(a, b):
    kid(a)
    kid(b)
    a.circle((0, 0), D / 2, color="ink", width=1.0, fill=LIGHT)
    a.circle((0, 0), D / 2 - 0.35, color="muted", width=0.4)
    a.circle((0, 0), D / 2 + 0.2, color="accent", width=1.4, dash="dashed")
    a.segment((D / 2 + 0.2, 0), (D / 2 + 1.6, -0.9), color="accent", width=1.4, dash="dashed")
    a.point((D / 2 + 0.2, 0), r=2.8, color="ink")
    span(a, (-D / 2, 0), (D / 2, 0), "7.4 cm", off=(0, -D / 2 - 1.0), pos="below")
    a.caption = "a string around a can"
    X = ruler(b, 0, 25, u=0.8, at=(0, 0), h=0.9, every=5)
    b.segment((X(0), 0.3), (X(C), 0.3), color="accent", width=1.4, dash="dashed")
    b.point((X(0), 0.3), r=2.2, color="accent")
    b.point((X(C), 0.3), r=2.8, color="ink")
    b.segment((X(C), 0.3), (X(C), 0), color="muted", width=0.5, dash="dotted")
    b.text((X(C), 0.45), "mark", pos="above")
    b.caption = "the string pulled straight: about 23.2 cm"
