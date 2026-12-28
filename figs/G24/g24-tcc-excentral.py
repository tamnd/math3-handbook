"""G24, Chapter 5, fig:tcc-excentral: the triangle of the excentres, with I as its orthocentre.

The program computes the excentres from the formulas of the kit. It asserts that A, B, C lie on the sides I_b I_c,
I_c I_a, I_a I_b, that I_a A, I_b B, I_c C are perpendicular to these sides and pass through I, that the angles of the
excentral triangle are 90 - A/2, 90 - B/2, 90 - C/2, and that the midpoint L of I I_a and the midpoint of I_b I_c lie
on the circumcircle of ABC at the ends of a diameter, with L on the perpendicular bisector of BC.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, circumcircle, dist, excircle, incircle, midpoint, orient, right_mark,  # noqa: E402
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(5.0, 4.4, 3.8)
O, R = circumcircle(A, B, C)
I, r = incircle(A, B, C)
Ia, _ = excircle(A, B, C)
Ib, _ = excircle(B, C, A)
Ic, _ = excircle(C, A, B)
for V, P, Q, X in [(A, Ib, Ic, Ia), (B, Ic, Ia, Ib), (C, Ia, Ib, Ic)]:
    assert abs(orient(P, V, Q)) < 1e-9 and (V - P) @ (V - Q) < 0
    assert abs((X - V) @ (Q - P)) < 1e-9
    assert abs(orient(X, I, V)) < 1e-9
for X, P, Q, half in [(Ia, Ib, Ic, angle(B, A, C) / 2), (Ib, Ic, Ia, angle(C, B, A) / 2),
                      (Ic, Ia, Ib, angle(A, C, B) / 2)]:
    assert np.isclose(angle(P, X, Q), 90 - half)
L = midpoint(I, Ia)
L2 = midpoint(Ib, Ic)
assert np.isclose(dist(O, L), R) and np.isclose(dist(O, L2), R) and np.allclose(midpoint(L, L2), O)
assert np.isclose(dist(L, B), dist(L, C)) and np.isclose(dist(L, B), dist(L, I))

ALT = ("A triangle ABC and the larger triangle of its excentres I_a, I_b, I_c. The vertex A lies on the side I_b I_c, "
       "B on I_c I_a and C on I_a I_b. The lines from I_a through A, from I_b through B and from I_c through C meet at "
       "the incentre I, at right angles to the sides. The circumcircle of ABC passes through the midpoint L of I I_a.")


@figure("g24-tcc-excentral", size=(3.2, 3.2), alt=ALT)
def excentral(cv):
    cv.circle(O, R, color="accent", width=0.8)
    cv.polygon([Ia, Ib, Ic], color="ink", width=0.8)
    cv.polygon([A, B, C], color="ink", width=1.0)
    for X, V in [(Ia, A), (Ib, B), (Ic, C)]:
        cv.segment(X, V, color="muted", width=0.6)
    right_mark(cv, A, Ib, Ia)
    for V, X in [(A, Ia), (B, Ib), (C, Ic)]:
        u = V - X
        cv.point(V, "ABC"[[id(A), id(B), id(C)].index(id(V))], pos=float(np.degrees(np.arctan2(u[1], u[0]))))
    for X, name in [(Ia, "I_a"), (Ib, "I_b"), (Ic, "I_c")]:
        u = X - I
        cv.point(X, name, pos=float(np.degrees(np.arctan2(u[1], u[0]))))
    cv.point(I, "I", pos=-55)
    cv.point(L, "L", pos=-45)
