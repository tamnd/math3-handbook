"""S16, Chapter 4: the figures of the chapter on isosceles triangles and the perpendicular bisector.

fig:iso-opening: two towns A and B, a railway r, the dashed set of points equally far from A and B, and the station S.
fig:iso-converse: (a) a triangle ABC with equal angles at B and C; (b) the same triangle named A, C, B.
fig:iso-larger-side: AC > AB, the point D of AC with AD = AB, and the isosceles triangle ABD.
fig:iso-triangle-inequality: AB extended beyond B to D with BD = BC, so AD = AB + BC.
fig:iso-shortest: the foot F of the perpendicular from P to l, and a second point Q of l.
fig:iso-rhs: (a) a right triangle ABC; (b) the right triangle DEF and the point G with FG = CB.
fig:iso-perp-bisector: the perpendicular bisector m of AB through the midpoint M, and a point P on it.
fig:iso-angle-bisector: the bisector OD of the angle AOB, a point P on it, and its feet F and G.

Method: points from coordinates with numpy; each function asserts the equal lengths and angles that its caption states.
"""
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.geom import A, unit


def ray(o, deg, r):
    return A((o[0] + r * math.cos(math.radians(deg)), o[1] + r * math.sin(math.radians(deg))))


def dist(p, q):
    return float(np.linalg.norm(A(p) - A(q)))


def ang(v, a, b):
    u, w = A(a) - A(v), A(b) - A(v)
    return math.degrees(math.acos(float(u @ w) / (np.linalg.norm(u) * np.linalg.norm(w))))


def foot(p, a, b):
    a, b, p = A(a), A(b), A(p)
    d = b - a
    return a + float((p - a) @ d) / float(d @ d) * d


@figure("s16-iso-opening", size=(4.2, 2.0))
def opening(c):
    Ta, Tb = A((0.8, 1.6)), A((3.0, 0.9))
    M = (Ta + Tb) / 2
    d = A((0.7, 2.2))
    assert abs(float(d @ (Tb - Ta))) < 1e-12
    S = M - M[1] / d[1] * d
    assert abs(S[1]) < 1e-12 and abs(dist(S, Ta) - dist(S, Tb)) < 1e-12
    c.segment((-0.3, 0), (4.2, 0), width=1.2)
    c.label((4.2, 0), "r", pos="right")
    c.segment(S - 0.15 * d, M + 0.3 * d, color="series2", dash="dashed")
    c.segment(S, Ta, color="series1")
    c.segment(S, Tb, color="series1")
    c.equal_marks(S, Ta, 1, color="series1")
    c.equal_marks(S, Tb, 1, color="series1")
    c.point(Ta, "A", pos="above left")
    c.point(Tb, "B", pos="above right")
    c.point(S, "S", pos="below right")
    c.text((3.4, -0.3), "railway", size="small")


@figure("s16-iso-converse", size=(3.7, 1.8), panels=2)
def converse(a, b):
    P, L, R = A((0, 1.6)), A((-1.0, 0)), A((1.0, 0))
    assert abs(ang(L, P, R) - ang(R, P, L)) < 1e-9 and abs(dist(P, L) - dist(P, R)) < 1e-12
    for cv, left, right in ((a, "B", "C"), (b, "C", "B")):
        cv.polygon([P, L, R])
        cv.angle(L, R, P, r=12, color="series1")
        cv.angle(R, P, L, r=12, color="series1")
        cv.point(P, "A", pos="above")
        cv.point(L, left, pos="below left")
        cv.point(R, right, pos="below right")
    a.caption = r"$\triangle ABC$"
    b.caption = r"$\triangle ACB$"


@figure("s16-iso-larger-side", size=(2.65, 1.8))
def larger_side(c):
    Pa, Pb, Pc = A((0, 1.6)), A((-0.6, 0)), A((2.4, 0))
    ab, ac = dist(Pa, Pb), dist(Pa, Pc)
    assert ac > ab
    D = Pa + ab / ac * (Pc - Pa)
    assert abs(dist(Pa, D) - ab) < 1e-12 and dist(Pa, D) < ac
    c.polygon([Pa, Pb, Pc])
    c.segment(Pb, D, color="series1", dash="dashed")
    c.equal_marks(Pa, Pb, 1)
    c.equal_marks(Pa, D, 1)
    c.angle(Pb, D, Pa, r=11, color="series1")
    c.angle(D, Pa, Pb, r=11, color="series1")
    c.angle(Pc, Pa, Pb, r=13, color="series2")
    c.point(Pa, "A", pos="above")
    c.point(Pb, "B", pos="below left")
    c.point(Pc, "C", pos="below right")
    c.point(D, "D", pos="above right")


@figure("s16-iso-triangle-inequality", size=(3.2, 1.9))
def triangle_inequality(c):
    Pa, Pb, Pc = A((0, 0)), A((1.6, 0.8)), A((2.8, 0))
    bc = dist(Pb, Pc)
    D = Pb + bc * unit(Pb - Pa)
    assert abs(dist(Pa, D) - (dist(Pa, Pb) + bc)) < 1e-12
    assert ang(Pc, Pa, D) > ang(D, Pa, Pc)
    c.polygon([Pa, Pb, Pc])
    c.segment(Pb, D, color="series1", dash="dashed")
    c.segment(Pc, D, color="series1")
    c.equal_marks(Pb, Pc, 1)
    c.equal_marks(Pb, D, 1)
    c.angle(D, Pb, Pc, r=11, color="series1")
    c.angle(Pc, D, Pb, r=11, color="series1")
    c.point(Pa, "A", pos="below left")
    c.point(Pb, "B", pos="above left")
    c.point(Pc, "C", pos="below right")
    c.point(D, "D", pos="above")


@figure("s16-iso-shortest", size=(2.9, 1.8))
def shortest(c):
    P, F, Q = A((1.0, 1.5)), A((1.0, 0)), A((2.6, 0))
    assert dist(P, Q) > dist(P, F)
    c.segment((-0.3, 0), (3.0, 0), arrow="<->")
    c.label((3.0, 0), r"\ell", pos="right")
    c.segment(P, F, color="series1")
    c.segment(P, Q, color="series2")
    c.right_angle(F, P, Q)
    c.point(P, "P", pos="above")
    c.point(F, "F", pos="below")
    c.point(Q, "Q", pos="below")


@figure("s16-iso-rhs", size=(4.5, 1.8), panels=2)
def rhs(a, b):
    C, Aa, B = A((0, 0)), A((0, 1.4)), A((1.0, 0))
    a.polygon([Aa, B, C])
    a.right_angle(C, B, Aa)
    a.point(Aa, "A", pos="above")
    a.point(B, "B", pos="below right")
    a.point(C, "C", pos="below left")
    a.equal_marks(Aa, B, 1)
    a.equal_marks(Aa, C, 2)
    a.caption = r"$\triangle ABC$"
    F, D, E, G = A((0, 0)), A((0, 1.4)), A((1.0, 0)), A((-1.0, 0))
    assert abs(dist(D, E) - dist(Aa, B)) < 1e-12 and abs(dist(D, F) - dist(Aa, C)) < 1e-12
    assert abs(dist(F, G) - dist(C, B)) < 1e-12 and abs(dist(D, G) - dist(D, E)) < 1e-12
    b.polygon([D, E, F])
    b.segment(F, G, color="series1", dash="dashed")
    b.segment(D, G, color="series1", dash="dashed")
    b.right_angle(F, E, D)
    b.equal_marks(D, E, 1)
    b.equal_marks(D, G, 1, color="series1")
    b.equal_marks(D, F, 2)
    b.point(D, "D", pos="above")
    b.point(E, "E", pos="below right")
    b.point(F, "F", pos="below")
    b.point(G, "G", pos="below left")
    b.caption = r"$\triangle DEF$ and $G$"


@figure("s16-iso-perp-bisector", size=(3.2, 2.2))
def perp_bisector(c):
    Pa, Pb, M, P = A((-1.2, 0)), A((1.2, 0)), A((0, 0)), A((0, 1.5))
    assert abs(dist(P, Pa) - dist(P, Pb)) < 1e-12
    c.segment(Pa, Pb)
    c.segment((0, -0.5), (0, 2.0), color="series2", arrow="<->")
    c.label((0, 2.0), "m", pos="right", color="series2")
    c.segment(P, Pa, color="series1")
    c.segment(P, Pb, color="series1")
    c.right_angle(M, Pb, P)
    c.equal_marks(M, Pa, 1)
    c.equal_marks(M, Pb, 1)
    c.equal_marks(P, Pa, 2, color="series1")
    c.equal_marks(P, Pb, 2, color="series1")
    c.point(Pa, "A", pos="below left")
    c.point(Pb, "B", pos="below right")
    c.point(M, "M", pos="below right")
    c.point(P, "P", pos="above left")


@figure("s16-iso-angle-bisector", size=(3.2, 2.0))
def angle_bisector(c):
    O = A((0, 0))
    Ta, Tb, Td = ray(O, 0, 3.0), ray(O, 56, 2.6), ray(O, 28, 3.0)
    P = ray(O, 28, 2.2)
    F, G = foot(P, O, Ta), foot(P, O, Tb)
    assert abs(dist(P, F) - dist(P, G)) < 1e-12
    assert float((F - O) @ (Ta - O)) > 0 and float((G - O) @ (Tb - O)) > 0
    c.segment(O, Ta, arrow="->")
    c.segment(O, Tb, arrow="->")
    c.segment(O, Td, color="series2", arrow="->")
    c.segment(P, F, color="series1")
    c.segment(P, G, color="series1")
    c.right_angle(F, Ta, P)
    c.right_angle(G, P, O)
    c.equal_marks(P, F, 1, color="series1")
    c.equal_marks(P, G, 1, color="series1")
    c.angle(O, Ta, Td, r=16, color="series2")
    c.angle(O, Td, Tb, r=19, color="series2")
    c.point(O, "O", pos="below left")
    c.point(ray(O, 0, 2.8), "A", pos="below")
    c.point(ray(O, 56, 2.4), "B", pos="left")
    c.point(ray(O, 28, 2.85), "D", pos="below right")
    c.point(P, "P", pos="above")
    c.point(F, "F", pos="below")
    c.point(G, "G", pos="above left")
