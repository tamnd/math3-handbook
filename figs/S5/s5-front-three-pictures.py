"""S5, front matter, fig:front-three-pictures. Three quarters in the three pictures of the book: (a) a square cut into
4 equal columns with 3 shaded, (b) the number line from 0 to 1 in quarters with a point at 3/4, (c) a bar of 4 equal
units with 3 shaded.

Method: each picture is drawn from the pair (3, 4); the point of (b) sits at 3/4 of the unit, computed as a Fraction.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, dot, fr, kid, numline, square, strip  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B = 3, 4


@figure("s5-front-three-pictures", size=(FULL, 1.75), panels=3, ratios=(1, 1.7, 1.5), share=False, alt="Three quarters as a square with 3 of 4 columns shaded, as a point on a number line, and as a bar with 3 of 4 units shaded.")
def three_pictures(a, b, c):
    for k in (a, b, c):
        kid(k)
    square(a, 1, B, shade=cells(range(1), range(A)), w=2.4)
    a.caption = "area model"
    X = numline(b, 0, 1, B, unit=4.0)
    dot(b, X(F(A, B)), 0.0)
    b.caption = "number line"
    strip(c, B, A, length=4.0, h=0.8)
    c.brace((0, 0.9), (4.0 * A / B, 0.9), fr(A, B))
    c.caption = "bar model"
