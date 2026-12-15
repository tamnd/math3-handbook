"""S6, Chapter 11, fig:lgraph-draw-steps. Three steps to draw the line graph of Minh's bean plant, measured once a
week for 6 weeks: (a) the axes, with a scale from 0 to 16 cm in steps of 1; (b) the points from the table; (c) the
points joined by straight lines.

Method: the heights are one list of Fractions; each panel calls frame() and then plot() with no points, points only,
or points and lines. Asserts check that every height lies on the scale.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from s6_lgraph import frame, plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

WEEKS = list(range(7))
H = [F(0), F(3, 2), F(4), F(17, 2), F(12), F(27, 2), F(14)]
assert all(0 <= v <= 16 for v in H) and len(H) == len(WEEKS)


@figure("s6-lgraph-draw-steps", size=(WIDE, 2.4), panels=3, share=False, alt="Three steps of a line graph of a bean plant: first the axes with a scale, then the points from the table, then the points joined by straight lines.")
def steps(a, b, c):
    for k, p in enumerate((a, b, c)):
        kid(p, "footnotesize")
        X, Y = frame(p, [str(w) for w in WEEKS], 0, 16, 1, label_every=4, w=3.2, h=2.6, xname="week",
                     yname="height in cm", size="footnotesize")
        if k == 1:
            plot(p, X, Y, H, join=False)
        if k == 2:
            plot(p, X, Y, H)
    a.caption = "axes and scale"
    b.caption = "the points"
    c.caption = "join the points"
