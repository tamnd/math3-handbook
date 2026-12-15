"""N3, Chapter 6, fig:mcon-components.

A set of the plane with three components: a filled blob C1, a circle C2 and a segment C3. Each piece is connected,
and any two are at a positive distance from each other.

The method: the program checks that the three pieces are at a positive distance from each other on a grid of their
points.
"""

import math

from mhb.figlib import FULL, figure


def blob(c, r, n=200):
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        rr = r * (1 + 0.15 * math.cos(2 * t) + 0.1 * math.sin(3 * t))
        out.append((c[0] + rr * math.cos(t), c[1] + rr * math.sin(t)))
    return out


C1 = blob((0.0, 0.0), 0.7)
CC, CR = (2.2, 0.3), 0.55
C2 = [(CC[0] + CR * math.cos(2 * math.pi * k / 200), CC[1] + CR * math.sin(2 * math.pi * k / 200)) for k in range(200)]
C3 = [(3.4 + 0.9 * t, -0.6 + 1.1 * t) for t in [k / 50 for k in range(51)]]
for X, Y in ((C1, C2), (C1, C3), (C2, C3)):
    assert min(math.dist(p, q) for p in X for q in Y) > 0.25
ALT = ("Three separate pieces in three colours: a shaded blob labelled C1, a circle labelled C2 and a slanted "
       "segment labelled C3.")


@figure("n3-mcon-components", size=(FULL * 0.75, 1.8), alt=ALT)
def comps(c):
    c.view(-1.0, 4.7, -0.95, 1.05)
    c.region(C1, color="series1")
    c.path(C1, color="series1", width=0.9, closed=True)
    c.path(C2, color="series2", width=1.2, closed=True)
    c.path(C3, color="series3", width=1.2)
    c.label((0.0, 0.0), "C_1", pos="center", size="footnotesize")
    c.label((CC[0], CC[1] - CR), "C_2", pos="below", size="footnotesize", color="series2")
    c.label(C3[0], "C_3", pos="right", size="footnotesize", color="series3")
