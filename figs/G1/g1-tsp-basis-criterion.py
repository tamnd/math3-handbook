"""G1, Chapter 1, fig:tsp-basis-criterion. The basis criterion: x lies in two basis sets B1 and B2, and a third basis set
B3 holds x and lies inside the intersection of B1 and B2.

The basis sets are open discs of the plane: B1 with centre (0, 0) and radius 1.2, B2 with centre (1.5, 0.3) and radius
1.0, and B3 with centre x = (0.8, 0.2) and radius 0.22. The program checks that x lies in B1 and in B2 and that B3
lies inside both, which holds because the radius of B3 is less than the distance from x to each circle.
"""

import math

from mhb.figlib import FULL, figure

C1, R1 = (0.0, 0.0), 1.2
C2, R2 = (1.5, 0.3), 1.0
X, R3 = (0.8, 0.2), 0.22
d1 = R1 - math.dist(X, C1)
d2 = R2 - math.dist(X, C2)
assert d1 > 0 and d2 > 0 and R3 < min(d1, d2)

ALT = ("Two overlapping discs B1 and B2 drawn as circles. The lens where they overlap is shaded. A point x lies in the "
       "lens, and a small dashed circle B3 around x lies inside the lens.")


@figure("g1-tsp-basis-criterion", size=(FULL, 1.9), alt=ALT)
def basis_criterion(c):
    lens = [(C1[0] + R1 * math.cos(t), C1[1] + R1 * math.sin(t))
            for t in (2 * math.pi * i / 720 for i in range(720))]
    lens = [p for p in lens if math.dist(p, C2) <= R2]
    arc2 = [(C2[0] + R2 * math.cos(t), C2[1] + R2 * math.sin(t))
            for t in (2 * math.pi * i / 720 for i in range(720))]
    arc2 = [p for p in arc2 if math.dist(p, C1) <= R1]
    # order the points of the lens by angle about x so that they form one closed curve
    pts = sorted(lens + arc2, key=lambda p: math.atan2(p[1] - X[1], p[0] - X[0]))
    c.region(pts)
    c.circle(C1, R1, color="ink", width=0.8)
    c.circle(C2, R2, color="ink", width=0.8)
    c.circle(X, R3, color="accent", width=1.0, dash="dashed")
    c.point(X, "x", pos="below", color="accent")
    c.label((C1[0] - R1 * 0.75, C1[1] + R1 * 0.75), "B_1", pos="above left")
    c.label((C2[0] + R2 * 0.75, C2[1] + R2 * 0.75), "B_2", pos="above right")
    c.label((X[0], X[1] + R3), "B_3", pos="above", color="accent")
