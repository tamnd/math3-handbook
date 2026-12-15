"""S4, Chapter 10, fig:kgl-km-line. Lan walks from her home to the school, 1 km. A number line from 0 m to 1000 m with
a tick and a lamp post at each 100 m, ten hops of 100 m, and 1000 m = 1 km at the end.

Method: the stops are range(0, 1001, 100); the code checks that there are ten hops of 100 m and that they make
1000 m.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import LIGHT, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import jumps, kid  # noqa: E402

STOPS = list(range(0, 1001, 100))
assert len(STOPS) - 1 == 10 and sum(b - a for a, b in zip(STOPS, STOPS[1:])) == 1000
S = 0.0048          # drawing units for 1 m


def house(c, x, y, w=0.55):
    rect(c, x - w / 2, y, x + w / 2, y + 0.45, fill=LIGHT)
    c.polygon([(x - w / 2 - 0.08, y + 0.45), (x + w / 2 + 0.08, y + 0.45), (x, y + 0.8)], color="ink", width=0.8,
              fill="white")


@figure("s4-kgl-km-line", size=(FULL, 1.75), alt="A number line from 0 to 1000 metres with a mark every 100 metres. A house is at 0 and a school at 1000. Ten hops of 100 metres join them, and 1000 metres is written as 1 km.")
def km_line(c):
    kid(c)
    c.path([(-0.2, 0), (1000 * S + 0.2, 0)], color="ink", width=0.5)
    for m in STOPS:
        c.segment((m * S, -0.08), (m * S, 0.08), color="ink", width=0.6)
        c.label((m * S, -0.1), str(m), pos="below", size="footnotesize", gap=1.0)
    jumps(c, [m * S for m in STOPS], y=0.05, labels=None, height=0.3)
    c.label((50 * S, 0.36), "100\\ \\text{m}", pos="above", color="accent", size="footnotesize", gap=0.5)
    house(c, -0.65, -0.1)
    rect(c, 1000 * S + 0.3, -0.1, 1000 * S + 1.1, 0.5, fill=LIGHT)
    c.polygon([(1000 * S + 0.25, 0.5), (1000 * S + 1.15, 0.5), (1000 * S + 0.7, 0.8)], color="ink", width=0.8,
              fill="white")
    rect(c, 1000 * S + 0.6, -0.1, 1000 * S + 0.8, 0.2, fill="white", width=0.5)
    c.brace((1000 * S, -0.55), (0, -0.55), "1000\\ \\text{m} = 1\\ \\text{km}", size="normalsize")
    c.text((1000 * S + 0.35, -0.3), "m", pos="center", size="footnotesize")
