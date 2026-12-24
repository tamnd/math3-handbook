"""D14, Chapter 3, fig:spcx-layers. The sets R_0 to R_3 in a graph with six vertices.

The program computes the sets R_i for the start 1 and checks the numbers of the text, also for the start 4.
"""

import math

from mhb.figlib import WIDE, figure, tint

EDGES = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (5, 2), (6, 5)]


def sizes(s):
    sets = [{s}]
    for _ in range(5):
        sets.append(sets[-1] | {v for u, v in EDGES if u in sets[-1]})
    return sets


SETS = sizes(1)
assert [len(r) for r in SETS] == [1, 3, 4, 5, 5, 5] and SETS[5] == {1, 2, 3, 4, 5}
assert SETS[1] == {1, 2, 3} and SETS[2] == {1, 2, 3, 4}
assert [len(r) for r in sizes(4)] == [1, 2, 3, 3, 3, 3]

AT = {1: (0, 0), 2: (1.7, 0.95), 3: (1.7, -0.95), 4: (3.4, 0), 5: (5.1, 0), 6: (6.9, 0)}
RIGHT = [0.5, 2.3, 4.0, 5.7]
TOP = [0.5, 1.4, 1.55, 1.7]
LOW = [-0.5, -1.4, -1.9, -2.4]
assert all((AT[v][0] < x) == (v in r) for x, r in zip(RIGHT, SETS) for v in AT)

ALT = ("Six circles with the numbers 1 to 6. The vertex 1 is at the left, 2 and 3 stand one above the other, then 4, 5 and "
       "6 follow to the right. Arrows go from 1 to 2 and 3, from 2 and 3 to 4, from 4 to 5, in an arc from 5 to 2, and "
       "from 6 to 5. Four dashed boxes, one in the other, enclose 1; then 1, 2, 3; then 1 to 4; then 1 to 5. Their labels "
       "are r0 = 1, r1 = 3, r2 = 4 and r3 = 5.")


@figure("d14-spcx-layers", size=(WIDE, 2.2), alt=ALT)
def layers(c):
    rad = 0.3
    for i in range(3, -1, -1):
        c.rounded_rect(-0.5 - 0.17 * i, LOW[i], RIGHT[i], TOP[i], 0.3, width=0.8, dash="dashed", color="muted",
                       fill=tint("accent", 0.74 + 0.07 * i))
    for i in range(4):
        x = 0.0 if i == 0 else (RIGHT[i] + RIGHT[i - 1]) / 2 - 0.05
        y = LOW[i] - 0.26
        c.label((x, y), f"r_{i} = {len(SETS[i])}", pos="center", size="footnotesize")
    for u, v in EDGES:
        if (u, v) == (5, 2):
            pts = []
            for k in range(41):
                s = k / 40
                a, m, b = AT[5], (4.3, 1.35), AT[2]
                pts.append(tuple((1 - s)**2 * p + 2 * s * (1 - s) * q + s * s * r for p, q, r in zip(a, m, b)))
            pts = [p for p in pts if min(math.dist(p, AT[5]), math.dist(p, AT[2])) > rad + 0.05]
            c.path(pts, width=0.8, arrow="->")
        else:
            (x0, y0), (x1, y1) = AT[u], AT[v]
            d = math.dist(AT[u], AT[v])
            t = (rad + 0.05) / d
            c.arrow((x0 + t * (x1 - x0), y0 + t * (y1 - y0)), (x1 - t * (x1 - x0), y1 - t * (y1 - y0)), width=0.8)
    for v, p in AT.items():
        c.circle(p, rad, width=0.8, fill="white")
        c.label(p, str(v), pos="center", size="footnotesize")
