"""G24, Chapter 5, fig:tcc-pedal: the pedal triangle of a point P, and the circle with the diameter PA.

The program computes the feet P_a, P_b, P_c of the perpendiculars from P to BC, CA, AB. It asserts that P_b and P_c lie
on the circle with the diameter PA, and that the sides of the pedal triangle are |PA| sin A, |PB| sin B, |PC| sin C.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, dist, foot, midpoint, pt, right_mark, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(5.0, 4.6, 4.0)
P = pt(2.9, 1.1)
Pa, Pb, Pc = foot(P, B, C), foot(P, C, A), foot(P, A, B)
K = midpoint(P, A)
for X in (Pb, Pc):
    assert np.isclose(dist(K, X), dist(P, A) / 2)
for (X, Y), V, (U, W) in [((Pb, Pc), A, (B, C)), ((Pc, Pa), B, (C, A)), ((Pa, Pb), C, (A, B))]:
    assert np.isclose(dist(X, Y), dist(P, V) * math.sin(math.radians(angle(U, V, W))))

ALT = ("A triangle ABC and a point P inside it. Segments from P meet BC, CA, AB at right angles in P_a, P_b, P_c, and "
       "these three feet form the pedal triangle, drawn in colour. A dashed circle with the diameter PA passes through "
       "P_b and P_c.")


@figure("g24-tcc-pedal", size=(2.8, 2.5), alt=ALT)
def pedal(cv):
    cv.circle(K, dist(P, A) / 2, color="muted", width=0.6, dash="dashed")
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.polygon([Pa, Pb, Pc], color="accent", width=0.9)
    cv.segment(P, A, color="muted", width=0.6)
    for X in (Pa, Pb, Pc):
        cv.segment(P, X, color="ink", width=0.6)
    right_mark(cv, Pa, C, P)
    right_mark(cv, Pb, A, P)
    right_mark(cv, Pc, B, P)
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=210)
    cv.point(C, "C", pos=-30)
    cv.point(P, "P", pos=-10)
    cv.point(Pa, "P_a", pos=-90)
    cv.point(Pb, "P_b", pos=10)
    cv.point(Pc, "P_c", pos=150)
