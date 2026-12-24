r"""G17, Chapter 6, fig:bsth-fixed.

The fixed subtrees of a and b, the bridge [p, q] of length k = 2, and a part of the axis of ab. The vertices of the axis are
b^-1 p, b^-1 m, q, m, p, am, aq, abm, abp, where m is the middle of the bridge.
"""

import math

from mhb.figlib import figure

NAMES = ["b^{-1}p", "", "q", "", "p", "", "aq", "", "abp"]
H = 0.95
AXIS = [(H * (k - 3), 0.0) for k in range(9)]
P, Q = NAMES.index("p"), NAMES.index("q")
assert P - Q == 2 and NAMES.index("aq") - Q == 2 * (P - Q)   # ab moves q to aq, by 2k


def turn(p, deg, r):
    return (p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg)))


ALT = ("A horizontal line of edges with the vertices b inverse p, q, p, aq and abp. At p a thick tree for a goes up, and at q a thick "
       "tree for b goes up. The dashed line runs below the horizontal line. Further thin edges leave the vertices.")


@figure("g17-bsth-fixed", size=(4.8, 1.75), alt=ALT)
def fixed(c):
    c.view(AXIS[0][0] - 0.55, AXIS[-1][0] + 0.55, -0.75, 1.75)
    c.path([(AXIS[0][0] - 0.45, 0), (AXIS[-1][0] + 0.45, 0)], color="ink", width=0.8)
    for k, p in enumerate(AXIS):
        if k in (P, Q):
            continue
        for deg in (62, 118):
            c.path([p, turn(p, deg, 0.34)], color="muted", width=0.6)
    for k, name in ((Q, "b"), (P, "a")):
        p = AXIS[k]
        stem = turn(p, 90, 0.55)
        left, right = turn(stem, 145, 0.55), turn(stem, 35, 0.55)
        tips = [turn(left, 110, 0.42), turn(right, 70, 0.42)]
        for u, v in ((p, stem), (stem, left), (stem, right), (left, tips[0]), (right, tips[1])):
            c.path([u, v], color="ink", width=2.4)
        for u, degs in ((left, (190,)), (right, (-10,)), (tips[0], (150, 70)), (tips[1], (110, 30))):
            for deg in degs:
                c.path([u, turn(u, deg, 0.26)], color="muted", width=0.6)
        for u in (stem, left, right, *tips):
            c.point(u, color="ink", r=1.8)
        c.label(stem, name, pos="above", gap=7)
    c.path([(AXIS[0][0] - 0.45, -0.13), (AXIS[-1][0] + 0.45, -0.13)], color="accent", width=1.4, dash="dashed")
    for p, name in zip(AXIS, NAMES):
        c.point(p, color="ink", r=2.0)
        if name:
            c.label((p[0], -0.13), name, pos="below", gap=4)
