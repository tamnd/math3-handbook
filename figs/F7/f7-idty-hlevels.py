"""F7, Chapter 11, fig:idty-hlevels. The first three h-levels, and a type above them.

Each panel is a small space, summed up by the number of its points up to a path and the number of its loops at a
point up to a homotopy. The program computes the least h-level from these two numbers: 0 for one point and one loop,
1 for at most one point and one loop, 2 for one loop at each point, and none of the three when a point has two
loops. The two loops of the last panel are the two permutations of a set of two elements, as in the groupoid model.
"""

import numpy as np

from f7idty import bezier, loop, mid_arrow, perms
from mhb.figlib import FULL, figure

H = 1.7
W = FULL / 4


def hlevel(points, loops):
    if loops > 1:
        return None
    return 0 if points == 1 else 1 if points == 0 else 2


PANELS = [(1, 1), (0, 1), (3, 1), (1, len(perms(2)))]
LEVELS = [hlevel(*k) for k in PANELS]
assert LEVELS == [0, 1, 2, None]
WORDS = ["level 0: contractible", "level 1: proposition", "level 2: set", "not a set"]
ALT = ("Four panels. First, a contractible type: a centre c with a path to each of five points around it. Second, a "
       "proposition: an empty type drawn as a dashed circle, or a single point. Third, a set: three points, and "
       "between two of them two paths joined by a shaded band, so at most one path up to a homotopy. Fourth, a type "
       "that is not a set: one point with two loops that no homotopy joins.")


@figure("f7-idty-hlevels", size=(FULL, H), alt=ALT)
def hlevels(c):
    c.view(0, FULL, 0, H)
    mid = [(i + 0.5) * W for i in range(4)]
    cy = 0.95
    ctr = (mid[0], cy)
    for a in np.linspace(0, 2 * np.pi, 6)[:-1] + 0.3:
        q = (ctr[0] + 0.45 * np.cos(a), cy + 0.45 * np.sin(a))
        c.arrow(ctr, q, color="series1", width=0.6)
        c.point(q, r=1.3)
    c.point(ctr, "c", pos=197, color="series2", r=2.0)

    c.circle((mid[1] - 0.38, cy), 0.22, color="muted", width=0.5, dash="dashed")
    c.text((mid[1], cy), "or", size="scriptsize", color="muted")
    c.point((mid[1] + 0.3, cy))

    x, y = (mid[2] - 0.4, cy - 0.1), (mid[2] + 0.4, cy - 0.1)
    p = bezier(x, (mid[2], cy + 0.45), y)
    q = bezier(x, (mid[2], cy + 0.05), y)
    c.region(np.vstack([p, q[::-1]]), color="series1", k=0.75)
    for cur, col in ((p, "series1"), (q, "series2")):
        c.curve(cur, color=col, width=0.8)
        mid_arrow(c, cur, color=col)
    c.points([x, y], ["x", "y"], pos=["left", "right"])
    c.point((mid[2], cy - 0.4))

    o = (mid[3], cy)
    for cx, col in ((mid[3] - 0.28, "series1"), (mid[3] + 0.28, "series2")):
        pts = loop((cx, cy), 0.28, o)
        c.curve(pts, color=col, width=0.8)
        mid_arrow(c, pts, color=col, at=0.5)
    c.point(o, r=2.0)

    for i in range(4):
        c.text((mid[i], 0.15), WORDS[i], size="scriptsize", color="muted")
