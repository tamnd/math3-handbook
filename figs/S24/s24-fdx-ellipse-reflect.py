"""S24, Chapter 5, fig:fdx-ellipse-reflect (02-fdx-reflection.md).

The ellipse x^2/25 + y^2/9 = 1 with the foci F1 = (-4, 0) and F2 = (4, 0). At P = (5 cos 1, 3 sin 1) the tangent
line makes equal angles with PF1 and PF2. The mirror image F2' of F2 in the tangent lies on the line F1P, at the
distance PF1 + PF2 = 10 from F1.
"""
import math

import numpy as np

from mhb.figlib import WIDE, figure

a, b, c0 = 5.0, 3.0, 4.0
t = 1.0
P = np.array([a * math.cos(t), b * math.sin(t)])
u = np.array([-a * math.sin(t), b * math.cos(t)])
u /= np.linalg.norm(u)
F1, F2 = np.array([-c0, 0.0]), np.array([c0, 0.0])
w = F2 - P
F2r = P + 2 * (w @ u) * u - w  # mirror image of F2 in the tangent
assert abs(np.linalg.norm(F2r - F1) - 2 * a) < 1e-9
d1, d2 = P - F1, F2r - F1
assert abs(d1[0] * d2[1] - d1[1] * d2[0]) < 1e-9

ALT = ("The ellipse with the foci F1 at (-4, 0) and F2 at (4, 0), and the point P on it up and to the right, near "
       "(2.7, 2.5). The tangent at P is drawn. A ray from F1 goes to P and is reflected to F2; arcs mark equal angles "
       "between the tangent and the two segments. The dashed segment from P to F2', the mirror image of F2 in the "
       "tangent, continues the line from F1 through P.")


@figure("s24-fdx-ellipse-reflect", size=(WIDE, 2.6), aspect="equal", alt=ALT)
def reflect(cv):
    cv.curve([(a * math.cos(s / 60 * math.pi), b * math.sin(s / 60 * math.pi)) for s in range(121)])
    T0, T1 = P - 3.2 * u, P + 3.0 * u
    cv.segment(tuple(T0), tuple(T1), color="ink")
    cv.arrow(tuple(F1), tuple(P))
    cv.arrow(tuple(P), tuple(F2))
    cv.segment(tuple(P), tuple(F2r), color="muted", dash="dashed")
    cv.segment(tuple(F2), tuple(F2r), color="muted", dash="dashed")
    cv.angle(tuple(P), tuple(T1), tuple(F1), r=14)
    cv.angle(tuple(P), tuple(F2), tuple(T0), r=14)
    cv.point(tuple(F1), "F_1", pos="below", color="accent")
    cv.point(tuple(F2), "F_2", pos="below", color="accent")
    cv.point(tuple(P), "P", pos="above")
    cv.point(tuple(F2r), "F_2'", pos="right", color="muted")
