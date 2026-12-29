"""G24, Chapter 12, fig:pbf-feuerbach: the nine-point circle touches the incircle and the three excircles.

The triangle has the sides a = 6, b = 5.4, c = 3.8. The program asserts |NI| = R/2 - r and |NJ| = R/2 + r_J for the three
excentres J, and it draws the four points of contact on the line of the two centres.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circumcircle, dist, excircle, incircle, nine_point_centre, touch_points, triangle_from_sides  # noqa: E402
from g24pbf import Lines  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = triangle_from_sides(6, 5.4, 3.8)
R = circumcircle(A, B, C)[1]
N = nine_point_centre(A, B, C)
I, r = incircle(A, B, C)
EX = [excircle(A, B, C), excircle(B, C, A), excircle(C, A, B)]
assert abs(dist(N, I) - (R / 2 - r)) < 1e-9
for J, rj in EX:
    assert abs(dist(N, J) - (R / 2 + rj)) < 1e-9
F = N + (I - N) * (R / 2) / dist(N, I)
FX = [N + (J - N) * (R / 2) / dist(N, J) for J, rj in EX]
assert abs(dist(F, I) - r) < 1e-9 and all(abs(dist(X, J) - rj) < 1e-9 for X, (J, rj) in zip(FX, EX))

WIN = (-2.2, 8.2, -2.6, 5.2)
TURN = (0, 0, 0, None)
NU = -0.35
SPOT = ((5.0, -2.2), (7.5, 4.6), (-1.6, 3.5))


def ang(P, Q):
    return float(np.degrees(np.arctan2(Q[1] - P[1], Q[0] - P[0])))


ALT = ("A triangle ABC with the side lines drawn long. The incircle omega lies inside the nine-point circle nu and "
       "touches it at F. The three excircles lie outside nu and touch it at F_a, F_b and F_c.")


@figure("g24-pbf-feuerbach", size=(4.4, 3.3), alt=ALT)
def feuerbach(cv):
    L = Lines(cv)
    cv.view(*WIN)
    circs = [(I, r)] + EX
    for O, rr in circs:
        cv.circle(O, rr, color="ink", width=0.7)
    cv.circle(N, R / 2, color="accent", width=1.0)
    V = [A, B, C]
    for i in range(3):
        P, Q = V[(i + 1) % 3], V[(i + 2) % 3]
        pts = [P, Q] + [touch_points(O, A, B, C)[i] for O, rr in circs]
        L.span(pts, color="muted", width=0.5, ext=0.3)
        L.seg(P, Q, color="ink", width=0.9)
    for P, n in zip(V, "ABC"):
        cv.point(P, n, pos=L.free(P))
    cv.point(F, "F", color="accent", pos=ang(N, F) + TURN[0])
    for X, n, t in zip(FX, ("F_a", "F_b", "F_c"), TURN[1:]):
        cv.point(X, n, color="accent", pos=180 if t is None else ang(N, X) + t)
    cv.label(I + r * np.array([np.cos(3.6), np.sin(3.6)]) * 0.5, "\\omega")
    cv.label(N + (R / 2) * np.array([np.cos(NU), np.sin(NU)]) * 1.15, "\\nu", color="accent")
    for (J, rj), n, xy in zip(EX, ("\\omega_a", "\\omega_b", "\\omega_c"), SPOT):
        cv.label(xy, n)

