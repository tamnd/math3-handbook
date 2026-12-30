"""G24, Chapter 12, fig:pbf-inversion: the inversion with the centre M that proves Feuerbach's theorem.

The triangle has B = (0, 0), C = (4, 0) and A = (-0.9, 3). The inversion has the centre M, the midpoint of BC, and the
radius |MD| = |b - c|/2. The program asserts that it takes H_a to S, that the reflection t of BC in AI touches the
incircle at T and the excircle at T_a, and that the images F and F_a of T and T_a lie on the nine-point circle and on
the two circles.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (dist, excircle, foot, incircle, inverse, line_meet, midpoint, nine_point_centre, orient,  # noqa: E402
                    pt, reflect, sides)
from g24pbf import Lines  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = pt(-0.9, 3.0), pt(0.0, 0.0), pt(4.0, 0.0)
a, b, c = sides(A, B, C)
I, r = incircle(A, B, C)
Ia, ra = excircle(A, B, C)
N = nine_point_centre(A, B, C)
M = midpoint(B, C)
nu = dist(N, M)
Ha = foot(A, B, C)
S = line_meet(A, I, B, C)
D, Dp = foot(I, B, C), foot(Ia, B, C)
delta = abs(b - c) / 2
assert abs(dist(M, D) - delta) < 1e-9 and abs(dist(M, Dp) - delta) < 1e-9
assert dist(inverse(Ha, M, delta), S) < 1e-9
P1, P2 = reflect(B, A, I), reflect(C, A, I)
T, Ta = foot(I, P1, P2), foot(Ia, P1, P2)
assert abs(dist(T, I) - r) < 1e-9 and abs(dist(Ta, Ia) - ra) < 1e-9 and abs(orient(P1, P2, S)) < 1e-9
F, Fa = inverse(T, M, delta), inverse(Ta, M, delta)
assert abs(dist(F, N) - nu) < 1e-9 and abs(dist(F, I) - r) < 1e-9
assert abs(dist(Fa, N) - nu) < 1e-9 and abs(dist(Fa, Ia) - ra) < 1e-9

ALT = ("A triangle ABC with its incircle omega, the excircle omega_a below the side BC and the nine-point circle nu. "
       "A small dashed circle has the centre M, the midpoint of BC, and passes through the touch points D and D'. The "
       "line t through S touches omega at T and omega_a at T_a. The lines MT and MT_a meet nu at F and F_a, where nu "
       "touches the two circles.")


@figure("g24-pbf-inversion", size=(3.5, 3.5), alt=ALT)
def inversion(cv):
    L = Lines(cv)
    circ = [(N, nu), (I, r), (Ia, ra)]
    cv.circle(I, r, color="ink", width=0.8)
    cv.circle(Ia, ra, color="ink", width=0.8)
    cv.circle(N, nu, color="accent", width=0.9)
    cv.circle(M, delta, color="muted", width=0.6, dash="dashed")
    L.span([Ha, C, B, M, S, D, Dp], color="ink", width=0.8, ext=0.35)
    L.seg(A, B, color="ink", width=0.8)
    L.seg(A, C, color="ink", width=0.8)
    L.span([A, I, S, Ia], color="muted", width=0.5, dash="dashed", ext=0.2)
    L.span([T, Ta, S], color="accent", width=0.8, ext=0.6)
    L.span([M, F, T], color="muted", width=0.5, ext=0.0)
    L.span([M, Fa, Ta], color="muted", width=0.5, ext=0.0)
    L.seg(A, Ha, color="muted", width=0.5, dash="dotted")
    for P, n in ((A, "A"), (B, "B"), (C, "C"), (S, "S")):
        cv.point(P, n, pos=L.free(P))
    for P, n, at in ((M, "M", 40), (Ha, "H_a", 215), (D, "D", 225), (Dp, "D'", 140)):   # beside the circles
        cv.point(P, n, pos=at)
    for P, n in ((T, "T"), (Ta, "T_a")):
        cv.point(P, n, pos=L.free(P))
    for P, n in ((F, "F"), (Fa, "F_a")):
        cv.point(P, n, color="accent", pos=L.free(P, [(N, nu)]))
    cv.label(I + r * pt(np.cos(2.4), np.sin(2.4)) * 1.18, "\\omega")
    cv.label(Ia + ra * pt(np.cos(-0.6), np.sin(-0.6)) * 1.1, "\\omega_a")
    cv.label(N + nu * pt(np.cos(4.0), np.sin(4.0)) * 1.12, "\\nu", color="accent")
    u = (T - Ta) / dist(T, Ta)
    cv.label(Ta - 0.6 * u, "t", color="accent", pos=180)
