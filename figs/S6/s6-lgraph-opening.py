"""S6, Chapter 11, fig:lgraph-opening. Lan's table of the temperature in the schoolyard, read every two hours from 6
to 18 o'clock, and the grid where she starts the graph: the first three readings are points, the others are still to
come.

Method: the readings are one list; the table is drawn from it, and the first three values are put on the grid of
frame() with plot() (not joined). Asserts check the readings that the text quotes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import rect, kid  # noqa: E402
from s6_lgraph import frame, plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

HOURS = [6, 8, 10, 12, 14, 16, 18]
TEMP = [12, 16, 20, 24, 26, 21, 18]
assert len(HOURS) == len(TEMP) and max(TEMP) == 26 and TEMP[HOURS.index(14)] == 26


@figure("s6-lgraph-opening", size=(WIDE, 2.8), alt="A table of the temperature at 6, 8, 10, 12, 14, 16 and 18 o'clock: 12, 16, 20, 24, 26, 21 and 18 degrees, and a grid with the first three readings drawn as points.")
def opening(c):
    kid(c, "normalsize")
    # the table, at the left
    x0, cw, rh = -4.4, 1.0, 0.36
    top = 3.0
    hr = 0.46  # the head row is a little taller, so the vi word (accent and tail) stays inside its cell
    rect(c, x0, top - hr, x0 + cw, top, fill="white")
    rect(c, x0 + cw, top - hr, x0 + 2 * cw, top, fill="white")
    c.text((x0 + cw / 2, top - hr / 2), "time", pos="center", size="normalsize")
    c.text((x0 + 1.5 * cw, top - hr / 2), "°C", pos="center", size="normalsize")
    for i, (hh, t) in enumerate(zip(HOURS, TEMP)):
        y1 = top - hr - rh * i
        rect(c, x0, y1 - rh, x0 + cw, y1)
        rect(c, x0 + cw, y1 - rh, x0 + 2 * cw, y1)
        c.text((x0 + cw / 2, y1 - rh / 2), f"{hh}:00", pos="center", size="normalsize")
        c.label((x0 + 1.5 * cw, y1 - rh / 2), str(t), pos="center", size="normalsize")
    X, Y = frame(c, [str(h) for h in HOURS], 0, 30, 2, label_every=5, w=5.6, h=2.6, xname="time (o'clock)",
                 yname="temperature in °C")
    plot(c, X, Y, TEMP[:3] + [None] * 4, join=False)
