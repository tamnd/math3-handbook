"""G2, Chapter 1, fig:hax-taxicab. The taxicab plane fails SAS.

With d(P, Q) = |x1 - x2| + |y1 - y2|, the triangles A = (0, 0), B = (-1, 1), C = (1, 1) and A' = (0, 0),
B' = (0, 2), C' = (2, 0) have AB = A'B' = 2, AC = A'C' = 2 and a right angle at A and at A'. But BC = 2 and
B'C' = 4. The program computes the taxicab lengths and the two angles.
"""

import numpy as np

from mhb.figlib import FULL, figure


def taxi(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


A, B, C = np.array([0, 0]), np.array([-1, 1]), np.array([1, 1])
A2, B2, C2 = np.array([0, 0]), np.array([0, 2]), np.array([2, 0])
assert taxi(A, B) == taxi(A2, B2) == 2 and taxi(A, C) == taxi(A2, C2) == 2
assert (B - A) @ (C - A) == 0 and (B2 - A2) @ (C2 - A2) == 0
assert taxi(B, C) == 2 and taxi(B2, C2) == 4

ALT = ("Two panels on a square grid. Left: a triangle with a right angle at A = (0, 0) and corners B = (-1, 1) and "
       "C = (1, 1); its sides have taxicab lengths 2, 2 and 2. Right: a triangle with a right angle at A' = (0, 0) "
       "and corners B' = (0, 2) and C' = (2, 0); its sides have taxicab lengths 2, 2 and 4.")


@figure("g2-hax-taxicab", size=(FULL, 1.9), panels=2, alt=ALT)
def taxicab(a, b):
    for c, (p, q, r), names, lab in ((a, (A, B, C), ("A", "B", "C"), ("2", "2", "2")),
                                     (b, (A2, B2, C2), ("A'", "B'", "C'"), ("2", "2", "4"))):
        c.grid(-1.5, 2.5, -0.5, 2.5, step=1.0)
        c.polygon([p, q, r], width=1.1)
        c.region([p, q, r], color="accent")
        c.right_angle(p, q, r)
        c.point(p, names[0], pos="below")
        c.point(q, names[1], pos="left" if names[1] == "B" else "above")
        c.point(r, names[2], pos="right")
        c.label((p + q) / 2, lab[0], pos="below left" if names[1] == "B" else "left", size="footnotesize")
        c.label((p + r) / 2, lab[1], pos="below right", size="footnotesize")
        c.label((q + r) / 2, lab[2], pos="above" if names[1] == "B" else "above right", size="footnotesize",
                color="accent")
