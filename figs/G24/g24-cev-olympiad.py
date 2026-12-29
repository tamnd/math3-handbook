"""G24, Chapter 4, fig:cev-olympiad: the two olympiad problems of Section 4.6.

(a) IMO 1982/5: the regular hexagon ABCDEF, the points M on AC and N on CE with AM/AC = CN/CE = 1/sqrt(3), the point
G where BE meets AC, and the triangle GCE of the solution, shaded. The program asserts that B, M, N are collinear and
the value EB/BG = -4. (b) CMO 1994/5: an acute triangle, the foot D, a point H inside AD, the points E and F, and the
parallel to BC through A, which meets DF at P and DE at Q. The program asserts |AP| = |AQ|, the equal angles at D, and
the positions of the solution.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle, dist, equal_angles, equal_lengths, foot, line_meet, orient, pt, right_mark,  # noqa: E402
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

HEX = [pt(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (150, 90, 30, -30, -90, -150)]
HA, HB, HC, HD, HE, HF = HEX
r = 1 / math.sqrt(3)
M = HA + r * (HC - HA)
N = HC + r * (HE - HC)
G = line_meet(HA, HC, HB, HE)
assert abs(orient(HB, M, N)) < 1e-12
assert np.isclose(float((HB - HE)[1] / (G - HB)[1]), -4.0)

A, B, C = triangle_from_sides(5.0, 4.6, 3.8)
assert max(angle(B, A, C), angle(A, B, C), angle(A, C, B)) < 80
D = foot(A, B, C)
H = A + 0.58 * (D - A)
E = line_meet(B, H, C, A)
F = line_meet(C, H, A, B)
P = line_meet(D, F, A, A + (C - B))
Q = line_meet(D, E, A, A + (C - B))
assert np.isclose(dist(A, P), dist(A, Q))
assert np.isclose(angle(F, D, H), angle(E, D, H))
assert float((F - D) @ (P - F)) > 0 and float((E - D) @ (Q - E)) > 0  # F between D and P, E between D and Q
assert float((P - A) @ (Q - A)) < 0  # A between P and Q

ALT = ("Two panels. (a) A regular hexagon ABCDEF with A at the upper left and B at the top, the vertices running "
       "clockwise. The diagonals AC and CE are drawn, and the segment BE meets AC at G. The triangle GCE is shaded. "
       "A line through B crosses AC at M and CE at N. (b) An acute triangle ABC with the altitude AD and a point H on "
       "it. The lines BH and CH meet the opposite sides at E and F. The parallel to BC through A meets the lines DF "
       "and DE at P and Q, with equal marks on AP and AQ, and equal arcs mark the angles FDH and EDH.")


@figure("g24-cev-olympiad", size=(5.35, 2.8), panels=2, share=False, alt=ALT)
def olympiad(a, b):
    a.region([G, HC, HE], color="accent")
    a.polygon(HEX, color="ink", width=1.1)
    a.segment(HA, HC, color="ink", width=0.8)
    a.segment(HC, HE, color="ink", width=0.8)
    a.segment(HB, HE, color="muted", width=0.6, dash="dashed")
    u = (N - HB) / dist(HB, N)
    a.segment(HB - 0.15 * u, N + 0.25 * u, color="accent", width=1.1)
    for X, n in zip(HEX, "ABCDEF"):
        a.point(X, n, pos=150 if n == "B" else math.degrees(math.atan2(X[1], X[0])))
    a.point(G, "G", pos=135)
    a.point(M, "M", pos=60)
    a.point(N, "N", pos=0)
    a.caption = "IMO 1982, Problem 5"
    b.segment(P, Q, color="muted", width=0.7)
    b.polygon([A, B, C], color="ink", width=1.1)
    b.segment(A, D, color="ink", width=0.8)
    b.segment(B, E, color="muted", width=0.6)
    b.segment(C, F, color="muted", width=0.6)
    b.segment(D, P, color="accent", width=0.9)
    b.segment(D, Q, color="accent", width=0.9)
    right_mark(b, D, A, C)
    equal_lengths(b, [(A, P), (A, Q)])
    equal_angles(b, [(D, F, H), (D, H, E)], r=12.0)
    for X, n, p in ((A, "A", 90), (B, "B", -135), (C, "C", -45), (D, "D", -90), (H, "H", 7), (E, "E", 10),
                    (F, "F", 180), (P, "P", 135), (Q, "Q", 45)):
        b.point(X, n, pos=p)
    b.caption = "CMO 1994, Problem 5"
