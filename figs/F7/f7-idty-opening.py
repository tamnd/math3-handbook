"""F7, Chapter 11, fig:idty-opening. Two paths between two points of a space with a hole, with and without a
homotopy between them.

Each panel is a space with a hole and two paths p and q from a to b, drawn as Bézier curves. The program closes
p followed by q backwards into a loop and computes its winding number around the centre of the hole: 0 on the left,
where the band between the paths misses the hole and is shaded as a homotopy, and -1 (once, clockwise) on the right, where the paths go
round different sides and no homotopy in the space joins them.
"""

import numpy as np

from f7idty import bezier, mid_arrow, winding
from mhb.figlib import FULL, figure, tint

H = 2.0
W = 2.45                       # the width of a panel
HOLE_R = 0.2
PANELS = {                     # the left end of the panel, and the middle control height of p and of q
    "left": (0.1, 1.75, 1.45),
    "right": (FULL - W - 0.1, 1.75, 0.15),
}


def geometry(x0, cp, cq):
    a, b = (x0 + 0.3, 1.0), (x0 + W - 0.3, 1.0)
    hole = (x0 + W / 2, 0.85)
    p = bezier(a, (x0 + W / 2, cp), b)
    q = bezier(a, (x0 + W / 2, cq), b)
    return a, b, hole, p, q


TURNS = {k: winding(np.vstack([g[3], g[4][::-1]]), g[2]) for k, g in
         ((k, geometry(*v)) for k, v in PANELS.items())}
assert TURNS == {"left": 0, "right": -1}       # p over the top, then q back below: clockwise
WORDS = {"left": "a homotopy joins p and q", "right": "no homotopy joins p and q"}
ALT = ("Two panels, each a shaded space with a round hole in the middle and two points a on the left and b on the "
       "right. On the left two paths p and q both pass above the hole, and the thin band between them is shaded: a "
       "homotopy joins p and q. On the right p passes above the hole and q below it, and no homotopy joins them.")


@figure("f7-idty-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    for k, (x0, cp, cq) in PANELS.items():
        a, b, hole, p, q = geometry(x0, cp, cq)
        t = np.linspace(0, 2 * np.pi, 100)
        blob = np.stack([x0 + W / 2 + (W / 2) * np.cos(t), 1.0 + 0.78 * np.sin(t)], axis=1)
        c.region(blob, color="muted", k=0.6)
        if TURNS[k] == 0:
            c.region(np.vstack([p, q[::-1]]), color="series1", k=0.45)
        c.circle(hole, HOLE_R, color="muted", width=0.5, fill="white")
        c.curve(p, color="series1", width=0.9)
        c.curve(q, color="series2", width=0.9)
        mid_arrow(c, p, color="series1")
        mid_arrow(c, q, color="series2")
        c.label(p[len(p) // 2], "p", pos="above", color="series1", size="footnotesize")
        c.label(q[len(q) // 2], "q", pos="below", color="series2", size="footnotesize")
        c.point(a, "a", pos="left")
        c.point(b, "b", pos="right")
        c.text((x0 + W / 2, 0.05), WORDS[k], size="scriptsize", color="muted")
