"""S6, Chapter 3, fig:rnd-same-line. Two number lines from 0 to 1 of the same length, one over the other. The top
line is cut into tenths and has a dot at 0.3. The bottom line is cut into hundredths, with a label at each tenth
written with two places (0.00, 0.10, ...), and has a dot at 0.30. A dashed line joins the two dots: they are at the
same place.

Method: the top line is dnumline() with step 1/10, the bottom line dnumline() with step 1/100, label_every=10 and
places=2; both use the same unit, so the two dots have the same x.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, dnumline, dot, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

V = F(3, 10)
U = 9.0
assert dec(V) == "0.3" and dec(V, 2) == "0.30"


@figure("s6-rnd-same-line", size=(WIDE, 2.0), alt="Two number lines from 0 to 1. The top one is cut into tenths with a dot at 0.3. The bottom one is cut into hundredths with a dot at 0.30. A dashed line shows that the dots are at the same place.")
def same_line(c):
    kid(c)
    X = dnumline(c, 0, 1, "0.1", y=0.0, unit=U, size="normalsize", small="normalsize", over=0.3)
    Y = dnumline(c, 0, 1, "0.01", y=-1.6, unit=U, label_every=10, places=2, size="small", small="small",
                 major="0.1", over=0.3)
    assert abs(X(V) - Y(V)) < 1e-9
    dot(c, X(V), 0.0, label=dec(V))
    dot(c, Y(V), -1.6)
    c.segment((X(V), -0.55), (Y(V), -1.45), dash="dashed", width=0.6)
    c.label((Y(V) + 0.15, -1.25), dec(V, 2), pos="right", color="accent")
