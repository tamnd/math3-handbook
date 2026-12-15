"""S12, Chapter 7, fig:sqr-bigger. A square of side x inside a square of side y, with a common corner, for
0 <= x < y. The big square is the small square and an L-shaped strip, so y^2 is more than x^2.

Method: x = 2.4 and y = 3.6. The strip is cut into two rectangles, x by (y - x) and y by (y - x). The code checks
that the three parts add up to y^2, and that the strip has a positive area.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import LIGHT, MID  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

X, Y = 2.4, 3.6
strip = X * (Y - X) + Y * (Y - X)
assert abs(X * X + strip - Y * Y) < 1e-12 and strip > 0


@figure("s12-sqr-bigger", size=(WIDE, 2.2), alt="A small square of side x sits in the lower left corner of a bigger square of side y. The rest of the big square is a shaded L-shaped strip.")
def bigger(c):
    c.polygon([(0, 0), (Y, 0), (Y, Y), (0, Y)], fill=MID, color="ink", width=0.8)
    c.polygon([(0, 0), (X, 0), (X, X), (0, X)], fill=LIGHT, color="ink", width=0.8)
    c.label((X / 2, X / 2), "x^2", pos="center", size="large")
    c.text(((X + Y) / 2, (X + Y) / 2 + 0.25), "strip", pos="center")
    c.brace((X, -0.05), (0, -0.05), "x")
    c.brace((-0.05, 0), (-0.05, Y), "y")
