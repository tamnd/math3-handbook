"""G24, Chapter 10, fig:ivc-vertex: inversion at a vertex with k^2 = bc, then the reflection in the bisector.

The triangle has a = 4, b = 6, c = 5, so s = 15/2 and bc/s = 4. The circle omega touches AB at K and AC at L with
|AK| = |AL| = bc/s, and the program asserts that it touches the circumcircle Gamma from inside at T. It asserts that I
is the midpoint of KL, that |AI| |AI_a| = bc, and that the map Phi (inversion at A with k^2 = bc, then the reflection in
the bisector of the angle A) takes B to C, K to the touch point E_a of the excircle on AC, L to F_a on AB, T to the
touch point D_a on BC, and I to I_a.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (circumcircle, dist, excircle, foot, incircle, inverse, midpoint, pt,  # noqa: E402
                    reflect, triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(4.0, 6.0, 5.0)
a, b, c = 4.0, 6.0, 5.0
s = (a + b + c) / 2
O, R = circumcircle(A, B, C)
I, r = incircle(A, B, C)
IA, RA = excircle(A, B, C)
U = (I - A) / dist(A, I)
HALF = math.acos(float(U @ ((B - A) / c)))
T0 = b * c / s
assert np.isclose(T0, 4.0)
K, L = A + T0 * (B - A) / c, A + T0 * (C - A) / b
Z = A + (T0 / math.cos(HALF)) * U
RHO = T0 * math.tan(HALF)
assert np.isclose(dist(Z, K), RHO) and np.isclose(dist(Z, L), RHO)
assert abs(float((Z - K) @ (B - A))) < 1e-9 and abs(float((Z - L) @ (C - A))) < 1e-9
assert np.isclose(dist(Z, O), R - RHO)
T = O + R * (Z - O) / dist(Z, O)
assert np.isclose(dist(T, Z), RHO)
assert np.allclose(midpoint(K, L), I)
assert np.isclose(dist(A, I) * dist(A, IA), b * c)


def phi(P):
    return reflect(inverse(P, A, math.sqrt(b * c)), A, A + U)


DA, EA, FA = foot(IA, B, C), foot(IA, C, A), foot(IA, A, B)
assert np.allclose(phi(B), C) and np.allclose(phi(C), B)
assert np.allclose(phi(K), EA) and np.allclose(phi(L), FA)
assert np.allclose(phi(T), DA) and np.allclose(phi(I), IA)

ALT = ("A triangle ABC with its circumcircle Gamma. A circle omega touches the side AB at K, the side AC at L, and "
       "Gamma from inside at T. The incentre I is the midpoint of KL. Below the side BC is the excircle opposite A, "
       "with the centre I_a on the bisector of the angle A, which passes through I. The excircle touches BC at D_a, "
       "and the lines AT and AD_a are drawn.")


@figure("g24-ivc-vertex", size=(2.9, 3.6), alt=ALT)
def vertex(cv):
    cv.circle(O, R, color="ink", width=1.0)
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.segment(B, FA, color="muted", width=0.6)
    cv.segment(C, EA, color="muted", width=0.6)
    cv.circle(Z, RHO, color="accent", width=1.0)
    cv.circle(IA, RA, color="muted", width=0.8)
    cv.segment(A, IA, color="muted", width=0.6, dash="dashed")
    cv.segment(A, T, color="accent", width=0.6)
    cv.segment(A, DA, color="accent", width=0.6)
    cv.segment(K, L, color="muted", width=0.6)
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=-150)
    cv.point(C, "C", pos=-5)
    cv.point(K, "K", pos=180)
    cv.point(L, "L", pos=0)
    cv.point(T, "T", pos=-60)
    cv.point(I, "I", pos=150)
    cv.point(IA, "I_a", pos=0)
    cv.point(DA)
    cv.label(DA + pt(-0.42, 0.27), "D_a", pos="center")
    cv.label(Z + 0.62 * RHO * pt(math.cos(math.radians(-165)), math.sin(math.radians(-165))), "\\omega", pos="center")
    cv.label(O + R * pt(math.cos(math.radians(135)), math.sin(math.radians(135))), "\\Gamma", pos=135)
