"""S7, back matter, fig:s7-mile-angles. Questions 1 and 2 of the milestone check. (a) Four angles P, Q, R and S of
40, 90, 130 and 180 degrees: acute, right, obtuse and straight. (b) A triangle ABC with the angle 48 degrees at A and
75 degrees at B; the angle at C is 180 - 48 - 75 = 57 degrees.

Method: the arms are drawn with polar(); C is where the rays from A at 48 degrees and from B at 180 - 75 degrees
meet, and an assert checks the angle at C.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_mile import LIGHT, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ANGLES = {"P": 40, "Q": 90, "R": 130, "S": 180}
VX = {"P": 0.0, "Q": 2.6, "R": 5.8, "S": 9.6}             # the vertices, far enough apart that no arms meet
A, B = (0.0, 0.0), (4.0, 0.0)
ta, tb = math.tan(math.radians(48)), math.tan(math.radians(75))
X = 4.0 * tb / (ta + tb)                        # the rays y = ta x and y = tb (4 - x) meet here
C = (X, ta * X)
ang = lambda v, p, q: math.degrees(math.acos(((p[0] - v[0]) * (q[0] - v[0]) + (p[1] - v[1]) * (q[1] - v[1])) / (math.dist(v, p) * math.dist(v, q))))  # noqa: E501, E731
assert abs(ang(C, A, B) - 57) < 1e-9 and abs(ang(A, B, C) - 48) < 1e-9


@figure("s7-mile-angles", size=(FULL, 1.5), panels=2, ratios=(1.9, 1), share=False, alt="Four angles P, Q, R and S: a small angle, a right angle, a wide angle and a straight angle. A triangle ABC with the angle 48 degrees at A and 75 degrees at B.")
def mile_angles(a, b):
    kid(a)
    kid(b)
    for k, (name, deg) in enumerate(ANGLES.items()):
        v = (VX[name], 0.0)
        a.segment(v, polar(v, 1.5, 0), width=1.0)
        a.segment(v, polar(v, 1.5, deg), width=1.0)
        if deg == 90:
            a.right_angle(v, polar(v, 1, 0), polar(v, 1, 90), s=6)
        else:
            a.arc(v, 0.35, 0, deg, color="accent", width=0.9)
        a.point(v, r=1.5)
        a.text((v[0] + (0.75 if deg < 180 else 0), -0.45), name, size="normalsize")
    a.caption = "four angles"
    b.polygon([A, B, C], fill=LIGHT, width=0.9)
    b.angle(A, B, C, label="48^\\circ", r=16)
    b.angle(B, C, A, label="75^\\circ", r=16)
    for p, n, pos in ((A, "A", "below left"), (B, "B", "below right"), (C, "C", "above")):
        b.label(p, n, pos=pos)
    b.caption = "a triangle"
