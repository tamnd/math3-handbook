"""S6, Chapter 11, fig:lgraph-parts. The finished line graph of the temperature in the schoolyard, with the name of
each part: the title, the time axis, the temperature axis with its scale, a point and a line piece.

Method: the same readings as fig:lgraph-opening, drawn with frame() and plot(); the names are text labels with thin
arrows to the parts. Asserts check that the arrows point at a real point and at a real piece.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import kid  # noqa: E402
from s6_lgraph import frame, plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

HOURS = [6, 8, 10, 12, 14, 16, 18]
TEMP = [12, 16, 20, 24, 26, 21, 18]
assert TEMP[2] == 20 and TEMP[5] == 21


@figure("s6-lgraph-parts", size=(WIDE, 3.2), alt="The line graph of the temperature in the schoolyard, with labels for the title, the time axis, the temperature axis and its scale, a point and a line piece.")
def parts(c):
    kid(c, "normalsize")
    X, Y = frame(c, [str(h) for h in HOURS], 0, 30, 2, label_every=5, w=6.4, h=2.6, xname="time (o'clock)",
                 yname="temperature in °C")
    pts = plot(c, X, Y, TEMP)
    c.text((3.2, 3.75), "The temperature in the schoolyard", pos="center", size="normalsize")
    c.text((-2.3, 3.75), "title", pos="center", size="normalsize", color="muted")
    c.path([(-1.9, 3.75), (0.15, 3.75)], color="muted", width=0.5, arrow="->")
    # a point
    p = pts[2]
    c.text((p[0] - 1.6, p[1] + 0.75), "a point", pos="center", size="normalsize", color="muted")
    c.path([(p[0] - 1.1, p[1] + 0.65), (p[0] - 0.1, p[1] + 0.08)], color="muted", width=0.5, arrow="->")
    # a line piece, between the 16 and 18 o'clock points
    m = ((pts[5][0] + pts[6][0]) / 2, (pts[5][1] + pts[6][1]) / 2)
    c.text((7.4, 2.7), "a line piece", pos="center", size="normalsize", color="muted")
    c.path([(7.3, 2.5), (m[0] + 0.08, m[1] + 0.08)], color="muted", width=0.5, arrow="->")
    # the axes
    c.text((7.5, 0.35), "time axis", pos="center", size="normalsize", color="muted")
    c.path([(7.5, 0.2), (6.75, 0.03)], color="muted", width=0.5, arrow="->")
    c.text((-2.4, 1.3), "scale", pos="center", size="normalsize", color="muted")
    c.path([(-2.0, 1.3), (-0.65, 1.3)], color="muted", width=0.5, arrow="->")
