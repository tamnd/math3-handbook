"""G24, Chapter 10, fig:ivc-map: the construction of the inverse point, and the similar triangles OAB and OB'A'.

(a) The circle of inversion has the centre O and the radius k. For P inside it, the perpendicular to OP at P meets the
circle at T, and the tangent at T meets the ray OP at P'. The program asserts the two right angles and
|OP| |OP'| = k^2. (b) The points A' and B' are the inverses of A and B. The program asserts |OA| |OA'| = k^2 and
|OB| |OB'| = k^2, the equal angles OAB = OB'A' and OBA = OA'B', and the distance formula of lem:ivc-similar.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, dist, inverse, perp, pt, right_mark  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def unit(deg):
    return pt(np.cos(np.radians(deg)), np.sin(np.radians(deg)))


O, K = pt(0, 0), 1.6
U = unit(12.0)
P = 0.95 * U
T = P + np.sqrt(K**2 - 0.95**2) * perp(U)
P1 = inverse(P, O, K)
assert np.isclose(dist(O, T), K) and np.isclose(dist(O, P) * dist(O, P1), K**2)
assert abs(float((T - O) @ (P1 - T))) < 1e-9 and abs(float((T - P) @ (P - O))) < 1e-9

KB = 1.5
A, B = 1.0 * unit(8.0), 1.25 * unit(58.0)
A1, B1 = inverse(A, O, KB), inverse(B, O, KB)
assert np.isclose(dist(O, A) * dist(O, A1), KB**2) and np.isclose(dist(O, B) * dist(O, B1), KB**2)
assert np.isclose(angle(O, A, B), angle(O, B1, A1)) and np.isclose(angle(O, B, A), angle(O, A1, B1))
assert np.isclose(dist(A1, B1), KB**2 * dist(A, B) / (dist(O, A) * dist(O, B)))
assert abs(angle(O, A, B) - angle(O, B, A)) > 10

ALT = ("Two panels. (a) A circle with the centre O. A point P inside it, the perpendicular to OP at P up to the point "
       "T of the circle, and the tangent at T, which meets the ray OP at P' outside the circle. Right angles at P and "
       "at T. (b) A point O and two rays from it. On the lower ray A, and A' farther out; on the upper ray B, and B' "
       "farther out. The triangles OAB and OB'A' have equal angles at A and B', and equal angles at B and A'.")


@figure("g24-ivc-map", size=(5.0, 2.4), panels=2, share=False, alt=ALT)
def map_fig(a, b):
    a.circle(O, K, color="ink", width=0.9)
    a.segment(O, P1 + 0.25 * U, color="muted", width=0.6)
    a.segment(O, T, color="muted", width=0.6)
    a.segment(P, T, color="accent", width=0.9)
    a.segment(T + 0.35 * (T - P1) / dist(T, P1), P1, color="accent", width=0.9)
    right_mark(a, P, O, T)
    right_mark(a, T, O, P1)
    a.point(O, "O", pos=-150)
    a.point(P, "P", pos=-80)
    a.point(T, "T", pos=95)
    a.point(P1, "P'", pos=-80)
    a.label(O + K * unit(-130), "\\Gamma", pos=-130)
    a.caption = "the construction"

    b.circle(O, KB, color="muted", width=0.6, dash="dashed")
    b.segment(O, A1 + 0.2 * unit(8.0), color="muted", width=0.6)
    b.segment(O, B1 + 0.2 * unit(58.0), color="muted", width=0.6)
    b.polygon([O, A, B], color="ink", width=0.9)
    b.polygon([O, B1, A1], color="accent", width=0.9)
    b.angle(A, B, O, r=8, color="ink")
    b.angle(B1, O, A1, r=8, color="ink")
    for r in (8, 10.2):
        b.angle(B, O, A, r=r, color="ink")
        b.angle(A1, B1, O, r=r, color="ink")
    b.point(O, "O", pos=-150)
    b.point(A, "A", pos=-90)
    b.point(B, "B", pos=160)
    b.point(A1, "A'", pos=-90)
    b.point(B1, "B'", pos=160)
    b.caption = "similar triangles"
