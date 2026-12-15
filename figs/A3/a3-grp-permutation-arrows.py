"""A3, Chapter 1, fig:grp-permutation-arrows. A permutation of five points, as arrows and as its cycles.

The permutation sigma sends 1 to 3, 2 to 4, 3 to 5, 4 to 2 and 5 to 1; in two-line notation its bottom row is
3 4 5 2 1. The left panel draws an arrow from each point of the top row to its image in the bottom row. The right panel
follows the arrows from each point until it returns: the cycles (1 3 5) and (2 4). The program computes the cycles
from the bottom row and colours each cycle with one colour in both panels.
"""

import math

from mhb.figlib import FULL, figure

SIGMA = {1: 3, 2: 4, 3: 5, 4: 2, 5: 1}


def cycles(p):
    seen, out = set(), []
    for i in sorted(p):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = p[j]
        out.append(c)
    return out


CYC = cycles(SIGMA)
assert CYC == [[1, 3, 5], [2, 4]]
COL = {x: ("series1" if x in CYC[0] else "series2") for x in SIGMA}

ALT = ("Left: the points 1 to 5 in a top row and again in a bottom row, with an arrow from each top point to its "
       "image: 1 to 3, 2 to 4, 3 to 5, 4 to 2, 5 to 1. The arrows of 1, 3, 5 are blue and those of 2 and 4 are "
       "orange. Right: the blue points 1, 3, 5 on a triangle of curved arrows, and the orange points 2 and 4 with "
       "two curved arrows between them.")


@figure("a3-grp-permutation-arrows", size=(FULL, 1.7), panels=2, alt=ALT)
def arrows(a, b):
    for i in SIGMA:
        a.point((i, 1.2), label=str(i), pos="above")
        a.point((i, 0), label=str(i), pos="below")
        a.arrow((i, 1.12), (SIGMA[i], 0.1), color=COL[i])
    a.caption = "two rows"
    # the 3-cycle on a triangle, the 2-cycle on a pair
    pts = {}
    for k, x in enumerate(CYC[0]):
        t = math.radians(90 - 120 * k)
        pts[x] = (0.75 * math.cos(t), 0.75 * math.sin(t))
    pts[2], pts[4] = (2.0, 0.0), (3.2, 0.0)
    for x, y in SIGMA.items():
        p, q = pts[x], pts[y]
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]
        bend = 0.22 if x in CYC[0] else 0.3
        ctrl = (mx + bend * dy, my - bend * dx)        # bend to the right of the direction of travel
        curve = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * ctrl[0] + t * t * q[0],
                  (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * ctrl[1] + t * t * q[1]) for t in
                 [0.12 + 0.76 * i / 30 for i in range(31)]]
        b.path(curve, color=COL[x], width=0.8, arrow="->")
    where = {1: "above", 3: "right", 5: "left", 2: "left", 4: "right"}
    for x, p in pts.items():
        b.point(p, color=COL[x])
        b.label(p, str(x), pos=where[x], size="footnotesize")
    b.caption = "cycles (1 3 5)(2 4)"
