"""S12, Chapter 9, fig:pyth-converse. The proof of the converse. (a) A triangle ABC with the sides a, b and c and
c^2 = a^2 + b^2; the angle at C is not yet known. (b) A triangle A'B'C' built with a right angle at C' and the legs
a and b; its hypotenuse is d.

Method: a = 2.4 and b = 3.2, so c = d = 4. Panel (a) is turned by 25 degrees and has no right angle mark. The code
checks that both triangles have the same three sides, so that SSS gives the right angle at C.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, dist2, tri  # noqa: E402

from mhb.figlib import figure  # noqa: E402

a, b = 2.4, 3.2
t = math.radians(25)
u, v = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
C1 = np.array([0.0, 0.0])
A1, B1 = C1 + b * u, C1 + a * v
C2 = np.array([0.0, 0.0])
A2, B2 = C2 + np.array([b, 0.0]), C2 + np.array([0.0, a])
assert abs(dist2(A1, B1) - (a * a + b * b)) < 1e-9
for (p1, q1), (p2, q2) in zip([(C1, A1), (C1, B1), (A1, B1)], [(C2, A2), (C2, B2), (A2, B2)]):
    assert abs(dist2(p1, q1) - dist2(p2, q2)) < 1e-9


@figure("s12-pyth-converse", size=(4.0, 1.9), panels=2, alt="Two triangles. The first, ABC, is turned and has the sides a, b and c, with a question mark at the angle C. The second, A prime B prime C prime, has a right angle at C prime, the legs a and b, and the hypotenuse d.")
def converse(p, q):
    tri(p, [C1, A1, B1], fill=LIGHT)
    p.angle(tuple(C1), tuple(A1), tuple(B1), r=10, label="?")
    p.point(tuple(C1), "C", pos="below left", r=1.2)
    p.point(tuple(A1), "A", pos="right", r=1.2)
    p.point(tuple(B1), "B", pos="above left", r=1.2)
    p.label(tuple((C1 + A1) / 2), "b", pos="below right")
    p.label(tuple((C1 + B1) / 2), "a", pos="left")
    p.label(tuple((A1 + B1) / 2), "c", pos="above right")
    tri(q, [C2, A2, B2], fill=LIGHT)
    q.right_angle(tuple(C2), tuple(A2), tuple(B2))
    q.point(tuple(C2), "C'", pos="below left", r=1.2)
    q.point(tuple(A2), "A'", pos="below right", r=1.2)
    q.point(tuple(B2), "B'", pos="above left", r=1.2)
    q.label(tuple((C2 + A2) / 2), "b", pos="below")
    q.label(tuple((C2 + B2) / 2), "a", pos="left")
    q.label(tuple((A2 + B2) / 2), "d", pos="above right")
