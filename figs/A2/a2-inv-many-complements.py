"""A2, Chapter 4, fig:inv-many-complements. One line U and three complements of it.

U is the x-axis. W1, W2 and W3 are the lines of (0, 1), (1, 2) and (-1, 1). The vector v = (2, 2) splits along
each: v = (2, 0) + (0, 2) = (1, 0) + (1, 2) = (4, 0) + (-2, 2). So its part in U depends on the complement. The
method: the program solves the three 2 by 2 systems and checks the parts.
"""

import numpy as np

from mhb.figlib import HALF, figure, style

V = np.array([2.0, 2.0])
DU = np.array([1.0, 0.0])
WS = [np.array([0.0, 1.0]), np.array([1.0, 2.0]), np.array([-1.0, 1.0])]
PARTS = []
for d in WS:
    a, b = np.linalg.solve(np.column_stack([DU, d]), V)
    PARTS.append(a * DU)
assert np.allclose([p[0] for p in PARTS], [2.0, 1.0, 4.0])

ALT = ("A horizontal line U and three other lines W1, W2, W3 through the origin. The point v = (2, 2) is joined "
       "to U by three dashed segments, each parallel to one of the W lines, which land at 2, 1 and 4 on U.")


@figure("a2-inv-many-complements", size=(HALF + 0.6, 1.9), alt=ALT)
def many_complements(c):
    c.segment((-1.6, 0), (4.6, 0), color="accent", width=style.CURVE)
    c.label((4.6, 0), "U", pos="right", color="accent")
    names = ["W_1", "W_2", "W_3"]
    ends = [1.35, 1.25, 1.5]
    places = ["above", "above", "above"]
    for d, p, nm, t, pl in zip(WS, PARTS, names, ends, places):
        c.segment(-0.25 * d / np.linalg.norm(d) * 2, t * 1.6 * d / np.linalg.norm(d) * 1.0, color="ink",
               width=style.CTRL)
        c.label(t * 1.6 * d / np.linalg.norm(d), nm, pos=pl)
        c.segment(V, p, color="muted", width=style.CONSTR, dash="dashed")
        c.point(p)
    c.point(V, "v", pos="above right")
    c.label(PARTS[0], "2", pos="below", color="muted")
    c.label(PARTS[1], "1", pos="below", color="muted")
    c.label(PARTS[2], "4", pos="below", color="muted")
