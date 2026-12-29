"""G24, Chapter 12, fig:pbf-imo2016: the figure of IMO 2016, Problem 1.

The base angle is theta = 24 degrees, with A = (0, 0) and F = (1, 0). The program asserts the facts of the common part
of the solutions: ED is parallel to AC, DA = DB, F is the incentre of DAB, the points A, B, D, E, M lie on one circle,
B, F, E are collinear, EFMD is a rhombus, and the lines BD, FX, ME pass through one point Z.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circle_through, dist, line_meet, midpoint, orient, pt, reflect, right_mark  # noqa: E402
from g24pbf import Lines  # noqa: E402

from mhb.figlib import figure  # noqa: E402

TH = math.radians(24)
A, F = pt(0.0, 0.0), pt(1.0, 0.0)
B = 2 * math.cos(TH) * pt(math.cos(-TH), math.sin(-TH))
C = line_meet(A, F, B, B + np.array([-(F - B)[1], (F - B)[0]]))
D = line_meet(A, pt(math.cos(TH), math.sin(TH)), midpoint(A, C), midpoint(A, C) + pt(0, 1))
E = line_meet(A, pt(math.cos(2 * TH), math.sin(2 * TH)), midpoint(A, D), midpoint(A, D) + np.array([-D[1], D[0]]))
M = midpoint(F, C)
X = E + M - A
G2 = circle_through(A, B, D)
Z = line_meet(B, D, M, E)
assert abs(dist(E, A) - dist(E, D)) < 1e-9 and abs(dist(D, A) - dist(D, C)) < 1e-9
assert abs(float((F - B) @ (C - B))) < 1e-9 and abs(orient(E, D, X)) < 1e-9
assert abs(dist(D, A) - dist(D, B)) < 1e-9
for P in (E, M):
    assert abs(dist(P, G2[0]) - G2[1]) < 1e-9
assert abs(orient(B, F, E)) < 1e-9 and dist(reflect(E, D, F), M) < 1e-9 and dist(D - E, M - F) < 1e-9
assert abs(orient(F, X, Z)) < 1e-9 and dist(reflect(B, E, M), X) < 1e-9

ALT = ("Triangle BCF with a right angle at B, and the point A on the line CF. The isosceles triangles ACD and AED stand "
       "above AC, and AMXE is a parallelogram. The points A, E, D, M, B lie on a circle. The lines BD, FX and ME are "
       "drawn and pass through one point Z.")


@figure("g24-pbf-imo2016", size=(3.6, 2.6), alt=ALT)
def imo2016(cv):
    L = Lines(cv)
    cv.circle(G2[0], G2[1], color="muted", width=0.5, dash="dashed")
    L.seg(A, C, color="ink", width=0.8)
    L.seg(A, B, color="ink", width=0.8)
    L.seg(B, C, color="ink", width=0.8)
    L.seg(B, F, color="ink", width=0.8)
    L.seg(A, D, color="ink", width=0.6)
    L.seg(D, C, color="ink", width=0.6)
    L.seg(A, E, color="ink", width=0.6)
    L.seg(E, X, color="ink", width=0.6)
    L.seg(M, X, color="ink", width=0.6)
    L.seg(F, E, color="ink", width=0.6, dash="dotted")
    L.span([B, D, Z], color="accent", width=0.8, ext=0.15)
    L.span([F, X, Z], color="accent", width=0.8, ext=0.15)
    L.span([M, E, Z], color="accent", width=0.8, ext=0.15)
    right_mark(cv, B, F, C)
    for P, n in ((A, "A"), (B, "B"), (D, "D"), (E, "E")):
        cv.point(P, n, pos=L.free(P, [G2]))
    cv.point(M, "M", pos=235)   # below AC, left of the circle
    for P, n in ((C, "C"), (F, "F"), (X, "X")):
        cv.point(P, n, pos=L.free(P))
    cv.point(Z, "Z", color="accent", pos=L.free(Z))
    cv.label(G2[0] + G2[1] * pt(math.cos(3.75), math.sin(3.75)) * 1.08, "\\Gamma_2")
