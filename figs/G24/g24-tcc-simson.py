"""G24, Chapter 5, fig:tcc-simson: the Simson line of a point P of the circumcircle passes through the midpoint of PH.

The program takes P on the arc AB away from C. It computes the feet P_a, P_b, P_c, the reflections Q_a, Q_b of P in
BC and CA, the orthocentre H and the midpoint X of PH. It asserts that P_a, P_b, P_c, X are collinear, that Q_a, Q_b,
H are collinear, and that one of the feet is outside its side.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circumcircle, foot, midpoint, on_circle, orient, orthocentre, reflect, right_mark, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(5.0, 4.4, 5.6)
O, R = circumcircle(A, B, C)
H = orthocentre(A, B, C)
P = on_circle((O, R), 105.0)
Pa, Pb, Pc = foot(P, B, C), foot(P, C, A), foot(P, A, B)
Qa, Qb = reflect(P, B, C), reflect(P, C, A)
X = midpoint(P, H)
assert orient(B, C, P) * orient(B, C, A) > 0 and orient(A, B, P) * orient(A, B, C) < 0
assert abs(orient(Pa, Pb, Pc)) < 1e-9 and abs(orient(Pa, Pb, X)) < 1e-9
assert abs(orient(Qa, Qb, H)) < 1e-9


def param(Y, U, V):
    return float((Y - U) @ (V - U)) / float((V - U) @ (V - U))


outside = [not (0 <= param(F, U, V) <= 1) for F, U, V in [(Pa, B, C), (Pb, C, A), (Pc, A, B)]]
assert sum(outside) == 1

ALT = ("A triangle ABC with its circumcircle and a point P on the arc AB away from C. The feet P_a, P_b, P_c of the "
       "perpendiculars from P to the side lines lie on one line, drawn in colour; one of them is on an extension of a "
       "side. The dashed segment from P to the orthocentre H crosses this line at its midpoint X.")


@figure("g24-tcc-simson", size=(3.0, 3.2), alt=ALT)
def simson(cv):
    cv.circle(O, R, color="muted", width=0.6)
    cv.polygon([A, B, C], color="ink", width=1.0)
    for F, U, V in [(Pa, B, C), (Pb, C, A), (Pc, A, B)]:
        t = param(F, U, V)
        if t < 0:
            cv.segment(U, F, color="ink", width=0.5)
        elif t > 1:
            cv.segment(V, F, color="ink", width=0.5)
        cv.segment(P, F, color="muted", width=0.6)
    feet = sorted([Pa, Pb, Pc, X], key=lambda Y: float(Y @ (Pb - Pc)))
    cv.segment(feet[0] + 0.15 * (feet[0] - feet[-1]), feet[-1] + 0.15 * (feet[-1] - feet[0]), color="accent", width=0.9)
    cv.segment(P, H, color="ink", width=0.6, dash="dashed")
    right_mark(cv, Pa, C, P)
    cv.point(A, "A", pos=30)
    cv.point(B, "B", pos=200)
    cv.point(C, "C", pos=-20)
    cv.point(P, "P", pos=150)
    cv.point(H, "H", pos=-30)
    cv.point(X, "X", pos=0)
    cv.point(Pa, "P_a", pos=-60)
    cv.point(Pb, "P_b", pos=0)
    cv.point(Pc, "P_c", pos=-50)
