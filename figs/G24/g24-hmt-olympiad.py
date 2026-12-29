"""G24, Chapter 6, fig:hmt-olympiad: the three olympiad problems of Section 6.6.

(a) IMO 1978/4. An isosceles triangle ABC, the circumcircle (O, R), and the circle (K, rho) that touches AB, AC and
the circumcircle from inside. The program asserts that K and the point of contact T are on the bisector at A, that
AT is a diameter, and that the midpoint of PQ is the incentre. (b) IMO 1982/2. A triangle that is not isosceles,
the midpoints M_i and the reflections S_i of the touch points in the bisectors. The program asserts that the sides
of S_1S_2S_3 are parallel to the sides of the triangle and that the three lines M_iS_i meet at one point Z.
(c) IMO 2005/5. A convex quadrilateral ABCD with |BC| = |DA|, the centre O of the rotation that takes B to D and C to
A, and two positions of E, F. The program asserts that both circles PQR pass through O.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (circle_through, dist, foot, incircle, line_meet, midpoint, orient, pt, reflect,  # noqa: E402
                    touch_points, triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

# (a) IMO 1978/4
A, B, C = pt(0.0, 2.6), pt(-1.1, 0.0), pt(1.1, 0.0)
O, R = circle_through(A, B, C)
al = math.atan2(1.1, 2.6)
dn = pt(0.0, -1.0)
x = 2 * R / (1 + math.sin(al))
K = A + x * dn
rho = x * math.sin(al)
T = A + 2 * R * dn
P, Q = foot(K, A, B), foot(K, A, C)
I, r = incircle(A, B, C)
assert np.isclose(dist(O, K), R - rho) and np.isclose(dist(O, T), R)
assert np.isclose(dist(K, P), rho) and np.isclose(dist(K, Q), rho)
assert np.allclose(midpoint(P, Q), I)

# (b) IMO 1982/2
A1, A2, A3 = triangle_from_sides(4.6, 2.1, 3.4)
V = [A1, A2, A3]
J, rj = incircle(A1, A2, A3)
TT = touch_points(J, A1, A2, A3)
S = [reflect(TT[i], V[i], J) for i in range(3)]
M = [midpoint(V[(i + 1) % 3], V[(i + 2) % 3]) for i in range(3)]
Z = line_meet(M[0], S[0], M[1], S[1])
assert abs(orient(M[2], S[2], Z)) < 1e-9
for i in range(3):
    j, k = (i + 1) % 3, (i + 2) % 3
    assert abs(orient(S[j], S[k], S[j] + V[k] - V[j])) < 1e-9

# (c) IMO 2005/5
QA, QB, QC = pt(-0.33, 1.55), pt(0.0, 0.0), pt(3.4, 0.0)
L = dist(QB, QC)
QD = QA + L * np.array([math.cos(math.radians(39)), math.sin(math.radians(39))])
for i in range(4):
    W = [QA, QB, QC, QD]
    assert orient(W[i], W[(i + 1) % 4], W[(i + 2) % 4]) > 0.3
a_, b_, c_, d_ = (complex(*W) for W in (QA, QB, QC, QD))
w = (a_ - d_) / (c_ - b_)
o_ = (d_ - w * b_) / (1 - w)
QO = pt(o_.real, o_.imag)
QP = line_meet(QA, QC, QB, QD)
POS = []
for t in (0.15, 0.6):
    E = QB + t * (QC - QB)
    F = QD + t * (QA - QD)
    assert np.isclose(dist(QB, E), dist(QD, F))
    Qt = line_meet(QB, QD, E, F)
    Rt = line_meet(E, F, QA, QC)
    c, rr = circle_through(QP, Qt, Rt)
    assert np.isclose(dist(QO, c), rr)
    POS.append((E, F, Qt, Rt, c, rr))

ALT = ("Three panels. (a) An isosceles triangle ABC with the apex A at the top and its circumcircle. A smaller "
       "circle touches AB at P, AC at Q and the circumcircle at T, the lowest point of the circumcircle. The "
       "segment PQ has its midpoint at the incentre I. (b) A triangle A_1A_2A_3 with its incircle. The midpoints "
       "M_1, M_2, M_3 of the sides and the points S_1, S_2, S_3 on the incircle form two triangles with parallel "
       "sides, and the three lines M_iS_i meet at Z. (c) A convex quadrilateral ABCD with BC and DA of equal "
       "length. Two positions of the points E on BC and F on DA are drawn, each with its circle through P, Q, R; "
       "both circles pass through the point O.")


@figure("g24-hmt-olympiad", size=(5.3, 2.6), panels=3, share=False, ratios=(0.62, 1.6, 0.9), alt=ALT)
def olympiad(p, q, s):
    p.circle(O, R, color="ink", width=0.8)
    p.polygon([A, B, C], color="ink", width=1.0)
    p.circle(K, rho, color="accent", width=0.8)
    p.segment(A, T, color="muted", width=0.5, dash="dashed")
    p.segment(P, Q, color="accent", width=0.6)
    p.point(A, "A", pos=90)
    p.point(B, "B", pos=180)
    p.point(C, "C", pos=0)
    p.point(P, "P", pos=150)
    p.point(Q, "Q", pos=30)
    p.point(I, "I", pos=-45)
    p.point(T, "T", pos=-90)
    p.caption = "1978"
    q.polygon(V, color="ink", width=1.0)
    q.circle(J, rj, color="muted", width=0.6)
    q.polygon(M, color="ink", width=0.6, dash="dashed")
    q.polygon(S, color="accent", width=0.8)
    for i in range(3):
        far = M[i] if dist(Z, M[i]) > dist(Z, S[i]) else S[i]
        q.segment(Z, far, color="muted", width=0.5)
    q.point(A1, "A_1", pos=90)
    q.point(A2, "A_2", pos=180)
    q.point(A3, "A_3", pos=0)
    q.point(M[0], "M_1", pos=-90)
    q.point(M[1], "M_2", pos=30)
    q.point(M[2], "M_3", pos=135)
    q.point(S[0], "S_1", pos=-90)
    q.point(S[1], "S_2", pos=0)
    q.point(S[2], "S_3", pos=100, gap=0.6)
    q.point(Z, "Z", pos=-90)
    q.caption = "1982"
    s.polygon([QA, QB, QC, QD], color="ink", width=1.0)
    s.segment(QA, QC, color="muted", width=0.5)
    s.segment(QB, QD, color="muted", width=0.5)
    for n, (E, F, Qt, Rt, c, rr) in enumerate(POS):
        s.circle(c, rr, color="accent", width=0.6)
        s.segment(E, F, color="ink", width=0.6)
    E, F, Qt, Rt, c, rr = POS[1]
    s.point(QA, "A", pos=90)
    s.point(QB, "B", pos=-135)
    s.point(QC, "C", pos=-45)
    s.point(QD, "D", pos=0)
    s.point(E, "E", pos=-90)
    s.point(F, "F", pos=130)
    s.point(QP, "P", pos=180)
    s.point(Qt, "Q", pos=165)
    s.point(Rt, "R", pos=-150)
    s.point(QO, "O", pos=0)
    s.caption = "2005"
