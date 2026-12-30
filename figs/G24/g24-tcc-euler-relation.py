"""G24, Chapter 5, fig:tcc-euler-relation: the chord AL of the circumcircle through I, and the circle with the centre L.

The program computes I, I_a and the point L where the bisector from A meets the circumcircle again. It asserts the
order A, I, L, I_a on the line, that L is the midpoint of I I_a with |LB| = |LC| = |LI|, that the power of I is
-|IA| |IL| = -2Rr, and Euler's relations |OI|^2 = R^2 - 2Rr and |OI_a|^2 = R^2 + 2R r_a.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circumcircle, dist, excircle, incircle, midpoint, second_point, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(4.4, 5.6, 4.0)
O, R = circumcircle(A, B, C)
I, r = incircle(A, B, C)
Ia, ra = excircle(A, B, C)
L = second_point(A, I, (O, R))
assert np.allclose(midpoint(I, Ia), L)
t = [float((P - A) @ (Ia - A)) for P in (A, I, L, Ia)]
assert t[0] < t[1] < t[2] < t[3]
assert np.isclose(dist(L, B), dist(L, I)) and np.isclose(dist(L, C), dist(L, I))
assert np.isclose(dist(I, A) * dist(I, L), 2 * R * r)
assert np.isclose(dist(O, I) ** 2, R * R - 2 * R * r)
assert np.isclose(dist(O, Ia) ** 2, R * R + 2 * R * ra)

ALT = ("A triangle ABC with its circumcircle, centre O. The line from A through the incentre I meets the circumcircle "
       "again at L and goes on to the excentre I_a. A dashed circle with the centre L passes through B, C, I and I_a. "
       "A segment joins O and I.")


@figure("g24-tcc-euler-relation", size=(2.8, 3.4), alt=ALT)
def euler(cv):
    cv.circle(O, R, color="accent", width=0.8)
    cv.circle(L, dist(L, B), color="muted", width=0.6, dash="dashed")
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.segment(A, Ia, color="ink", width=0.6)
    cv.segment(O, I, color="ink", width=0.8)
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=200)
    cv.point(C, "C", pos=-20)
    cv.point(O, "O", pos=150)
    cv.point(I, "I", pos=150)
    cv.point(L, "L", pos=-40)
    cv.point(Ia, "I_a", pos=-90)
