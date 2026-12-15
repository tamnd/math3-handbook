"""S12, Chapter 6, fig:simf-aa-proof. The proof of the AA test. The triangles ABC and DEF have equal angles at A
and D and at B and E. The enlargement from A with the scale factor k = DE / AB takes ABC to AB_1C_1, and AB_1C_1 is
congruent to DEF by the ASA test.

Method: DEF is AB_1C_1 after a turn and a slide. The code checks that AB_1 = DE, that the angles at A and D and at
B and E are equal, and that each side of DEF is k times the matching side of ABC.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_simf import IMAGE, LINE, MIDDLE, START, P, dist, enlarge  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B, C = P(0, 0), P(1.5, 0), P(0.5, 1.0)
K = 1.6
B1, C1 = enlarge(B, A, K), enlarge(C, A, K)


def turn(x, deg):
    t = math.radians(deg)
    return P(x[0] * math.cos(t) - x[1] * math.sin(t), x[0] * math.sin(t) + x[1] * math.cos(t))


SHIFT = P(3.3, 0.1)
D, E, F = (turn(x, 10) + SHIFT for x in (A, B1, C1))


def ang(v, p, q):
    u, w = p - v, q - v
    return math.degrees(math.acos(u @ w / (math.hypot(*u) * math.hypot(*w))))


assert abs(dist(A, B1) - dist(D, E)) < 1e-9
assert abs(ang(A, B, C) - ang(D, E, F)) < 1e-9 and abs(ang(B, A, C) - ang(E, D, F)) < 1e-9
for (p, q), (r, s) in (((A, B), (D, E)), ((B, C), (E, F)), ((C, A), (F, D))):
    assert abs(dist(r, s) - K * dist(p, q)) < 1e-9


@figure("s12-simf-aa-proof", size=(WIDE, 1.9), alt="On the left a small triangle A B C inside a larger dashed triangle A B one C one with the same corner A. On the right a triangle D E F of the same size as the dashed triangle. One arc marks the equal angles at A and D, and two arcs mark the equal angles at B and E.")
def simf_aa_proof(a):
    a.polygon([A, B1, C1], fill=MIDDLE, color="muted", width=LINE, dash="dashed")
    a.polygon([A, B, C], fill=START, color="ink", width=LINE)
    a.polygon([D, E, F], fill=IMAGE, color="accent", width=LINE)
    a.angle(A, B, C, r=10)
    a.angle(D, E, F, r=10)
    for v, p, q in ((B, C, A), (B1, C1, A), (E, F, D)):
        a.angle(v, p, q, r=8)
        a.angle(v, p, q, r=10.5)
    for p, s, pos in ((A, "A", "below left"), (B, "B", "below"), (C, "C", "left"), (B1, "B_1", "below"),
                      (C1, "C_1", "above"), (D, "D", "below left"), (E, "E", "below right"), (F, "F", "above")):
        a.point(p, s, pos=pos)
