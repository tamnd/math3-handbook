"""S16, Chapter 11: the figures of the chapter on constructions with ruler and compasses.

fig:cns-opening: (a) the bisector of an angle from three arcs; (b) an angle of 60 degrees and the two rays at 20 and
  40 degrees that no construction can find.
fig:cns-two-circles: two circles with radii r and s and centres d apart: (a) d > r + s; (b) |r - s| < d < r + s, with
  the common points P and Q; (c) d < |r - s|.
fig:cns-triangles: (a) Euclid's equilateral triangle on AB; (b) a triangle from three lengths a, b, c, with the second
  point A' below BC.
fig:cns-copy-angle: (a) the angle ABC with the arc PQ; (b) the copy XEY on the ray ED.
fig:cns-bisect: (a) the perpendicular bisector PQ of AB and the midpoint M; (b) the bisector of the angle BAC through
  the point D beyond BC.
fig:cns-perp-parallel: (a) the perpendicular from P to the line l; (b) the parallel n through P, as the perpendicular
  to the perpendicular m.
fig:cns-tangents: the circle with centre O, the point P outside, the circle on the diameter OP, and the two tangents.
fig:cns-ssa: the angle of 30 degrees at A, AB = 10, and the circle with centre B and radius 7 that cuts the ray at
  C1 and C2.
fig:cns-divide: a segment AB divided into five equal parts with parallel lines.
fig:cns-arithmetic: (a) the fourth proportional x = bc / a; (b) the square root of a on a semicircle.
fig:cns-neusis: Archimedes' trisection with a marked ruler: CD = OC = OB, and the angle at D is a third of AOB.
fig:cns-wrong-trisection: an isosceles triangle with apex angle 120 degrees whose base is cut into three equal parts;
  the middle angle is larger than the outer two.

Method: points from coordinates with numpy; each function asserts the facts its caption states (distances, equal
angles, parallel lines, the number of common points).
"""
import math

import numpy as np

from mhb.figlib import figure
from mhb.figlib.geom import A, intersect_lines, perp, unit


def pol(deg, r=1.0, c=(0.0, 0.0)):
    return A((c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg))))


def dist(p, q):
    return float(np.linalg.norm(A(p) - A(q)))


def ang(v, a, b):
    u, w = A(a) - A(v), A(b) - A(v)
    return math.degrees(math.acos(float(u @ w) / (np.linalg.norm(u) * np.linalg.norm(w))))


def deg_of(v):
    return math.degrees(math.atan2(v[1], v[0]))


def circles_meet(c1, r1, c2, r2):
    """The common points of two circles: the one on the left of c1 -> c2 first."""
    c1, c2 = A(c1), A(c2)
    d = dist(c1, c2)
    assert abs(r1 - r2) < d < r1 + r2
    x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    h = math.sqrt(r1 * r1 - x * x)
    u = unit(c2 - c1)
    return c1 + x * u + h * perp(u), c1 + x * u - h * perp(u)


def line_circle(p, q, c, r):
    """The two points where the line pq meets the circle (c, r), in the order of the direction p -> q."""
    p, c = A(p), A(c)
    u = unit(A(q) - p)
    b = float((p - c) @ u)
    disc = b * b - (float((p - c) @ (p - c)) - r * r)
    assert disc > 0
    t1, t2 = -b - math.sqrt(disc), -b + math.sqrt(disc)
    return p + t1 * u, p + t2 * u


def arc_at(cv, c, r, p, spread=18, **kw):
    """A short arc of the circle (c, r) around its point p."""
    a = deg_of(A(p) - A(c))
    kw.setdefault("color", "series2")
    kw.setdefault("width", 0.5)
    cv.arc(c, r, a - spread, a + spread, **kw)


ALT_CNS_OPENING = ("(a) Angle at A; an arc about A cuts the arms at B and C, small arcs cross at D, dashed AD "
                   "halves the angle, an arc on each half. Label: bisect: easy. (b) Angle at O marked 60 degrees; "
                   "two dashed rays end in question marks. Label: trisect: question mark.")


@figure("s16-cns-opening", size=(4.6, 1.9), panels=2, alt=ALT_CNS_OPENING)
def opening(a, b):
    V = A((0.0, 0.0))
    B, C = pol(0, 1.0), pol(70, 1.0)
    D = max(circles_meet(B, 0.9, C, 0.9), key=lambda X: dist(X, V))
    assert abs(ang(V, B, D) - ang(V, D, C)) < 1e-9 and abs(ang(V, B, D) - 35) < 1e-9
    a.segment(V, pol(0, 1.9), color="series1", width=1.1)
    a.segment(V, pol(70, 1.9), color="series1", width=1.1)
    a.arc(V, 1.0, -8, 78, color="series2", width=0.5)
    arc_at(a, B, 0.9, D, 20)
    arc_at(a, C, 0.9, D, 20)
    a.segment(V, V + 1.9 * unit(D - V), color="series3", dash="dashed")
    a.angle(V, B, D, r=16)
    a.angle(V, D, C, r=19)
    a.point(V, "A", pos="below left")
    # B and C sit on the arc, and D where the two small arcs cross the dashed bisector: each name goes into
    # the widest free angle at its point.
    a.point(B, "B", pos="below right")
    a.point(C, "C", pos=115)
    a.point(D, "D", pos=305)
    a.caption = "bisect: easy"

    b.segment(V, pol(0, 1.9), color="series1", width=1.1)
    b.segment(V, pol(60, 1.9), color="series1", width=1.1)
    for t in (20, 40):
        b.segment(V, pol(t, 1.75), color="muted", dash="dashed")
        b.label(pol(t, 1.75), "?", pos=t, math=False)
    # The 60 degree label goes outside its arc, half way between the two dashed rays, clear of both.
    b.angle(V, pol(0, 1), pol(60, 1), r=50)
    b.label(pol(30, 1.12), r"60^\circ", pos="center")
    b.point(V, "O", pos="below left")
    b.caption = "trisect: ?"


ALT_CNS_TWO_CIRCLES = ("Large circle about A, small about B. (a) Apart; dashed AB. Label: d greater than r plus s. "
                       "(b) Crossing at P and Q. Label: d between the absolute value of r minus s and r plus s. (c) "
                       "Nested. Label: d less than the absolute value of r minus s.")


@figure("s16-cns-two-circles", size=(5.3, 1.55), panels=3, alt=ALT_CNS_TWO_CIRCLES)
def two_circles(p, q, w):
    r, s = 1.0, 0.6
    for cv, d, cap in ((p, 1.9, "d > r + s"), (q, 1.2, "|r - s| < d < r + s"), (w, 0.22, "d < |r - s|")):
        C1, C2 = A((0.0, 0.0)), A((d, 0.0))
        cv.circle(C1, r, color="series1")
        cv.circle(C2, s, color="series2")
        cv.segment(C1, C2, color="muted", dash="dashed")
        cv.point(C1, "A", pos="below left" if d > 1 else "left")
        cv.point(C2, "B", pos="below right" if d > 1 else "right")
        cv.caption = f"${cap}$".replace("|", r"\lvert ", 1).replace("|", r"\rvert ", 1)
        if cap.startswith("|"):
            P, Q = circles_meet(C1, r, C2, s)
            assert abs(dist(P, C1) - r) < 1e-12 and abs(dist(P, C2) - s) < 1e-12 and P[1] > 0 > Q[1]
            cv.point(P, "P", pos="above")
            cv.point(Q, "Q", pos="below")
        else:
            assert d > r + s or d < r - s


ALT_CNS_TRIANGLES = ("(a) The equilateral triangle ABC; arcs about A and B cross at C. (b) The triangle ABC with BC "
                     "marked a, CA b and AB c; two arcs cross at A above BC, and two dashed arcs at a faint A' "
                     "below it.")


@figure("s16-cns-triangles", size=(4.6, 2.0), panels=2, alt=ALT_CNS_TRIANGLES)
def triangles(p, q):
    Pa, Pb = A((0.0, 0.0)), A((1.0, 0.0))
    C = circles_meet(Pa, 1.0, Pb, 1.0)[0]
    assert abs(dist(C, Pa) - 1) < 1e-12 and abs(dist(C, Pb) - 1) < 1e-12
    p.arc(Pa, 1.0, 20, 100, color="series2", width=0.5)
    p.arc(Pb, 1.0, 80, 160, color="series2", width=0.5)
    p.polygon([Pa, Pb, C], color="series1", width=1.1)
    p.point(Pa, "A", pos="below left")
    p.point(Pb, "B", pos="below right")
    p.point(C, "C", pos="above")
    p.caption = "equilateral"

    a, b, c = 1.5, 1.2, 0.9
    B, C = A((0.0, 0.0)), A((a, 0.0))
    P, P2 = circles_meet(B, c, C, b)
    assert abs(dist(P, B) - c) < 1e-12 and abs(dist(P, C) - b) < 1e-12 and P[1] > 0 > P2[1]
    arc_at(q, B, c, P, 22)
    arc_at(q, C, b, P, 18)
    arc_at(q, B, c, P2, 14, dash="dashed")
    arc_at(q, C, b, P2, 12, dash="dashed")
    q.polygon([B, C, P], color="series1", width=1.1)
    q.label((B + P) / 2, "c", pos="left")
    q.label((C + P) / 2, "b", pos="above right")
    q.label((B + C) / 2, "a", pos="below")
    q.point(B, "B", pos="left")
    q.point(C, "C", pos="right")
    q.point(P, "A", pos="above")
    q.point(P2, "A'", pos="below", color="muted", lcolor="muted")
    q.caption = "three sides"


ALT_CNS_COPY_ANGLE = ("(a) The angle ABC; an arc about B cuts the arms at P and Q; dashed PQ. (b) The ray ED with X "
                      "on it; arcs about E and X cross at Y; the ray EY and dashed XY.")


@figure("s16-cns-copy-angle", size=(4.6, 1.75), panels=2, alt=ALT_CNS_COPY_ANGLE)
def copy_angle(p, q):
    t, r = 48, 0.9
    B = A((0.0, 0.0))
    Pp, Pq = pol(0, r), pol(t, r)
    p.segment(B, pol(0, 1.7), color="series1", width=1.1)
    p.segment(B, pol(t, 1.7), color="series1", width=1.1)
    p.arc(B, r, -8, t + 8, color="series2", width=0.5)
    p.segment(Pp, Pq, color="muted", dash="dashed")
    p.point(B, "B", pos="below left")
    p.point(pol(0, 1.7), "A", pos="below")
    p.point(pol(t, 1.7), "C", pos="left")
    p.point(Pp, "P", pos="below right")
    p.point(Pq, "Q", pos="left")
    p.caption = "the angle"

    E = A((0.0, 0.0))
    X = pol(0, r)
    Y = circles_meet(E, r, X, dist(Pp, Pq))[0]
    assert abs(ang(E, X, Y) - t) < 1e-9
    q.segment(E, pol(0, 1.7), color="series1", width=1.1)
    q.segment(E, E + 1.7 * unit(Y - E), color="series3", width=1.1)
    q.arc(E, r, -8, t + 10, color="series2", width=0.5)
    arc_at(q, X, dist(Pp, Pq), Y, 20)
    q.segment(X, Y, color="muted", dash="dashed")
    q.point(E, "E", pos="below left")
    q.point(pol(0, 1.7), "D", pos="below")
    q.point(X, "X", pos="below right")
    q.point(Y, "Y", pos="left")
    q.caption = "the copy"


ALT_CNS_BISECT = ("(a) Segment AB; arcs cross at P above, Q below; PQ is perpendicular to AB at M, one tick on AM "
                  "and MB. (b) Angle at A; an arc cuts the arms at C and B, dashed CB; small arcs cross at D; ray "
                  "AD meets CB at M.")


@figure("s16-cns-bisect", size=(4.6, 2.1), panels=2, alt=ALT_CNS_BISECT)
def bisect(p, q):
    Pa, Pb = A((0.0, 0.0)), A((1.0, 0.0))
    P, Q = circles_meet(Pa, 1.0, Pb, 1.0)
    M = (P + Q) / 2
    assert dist(M, (Pa + Pb) / 2) < 1e-12
    for c0 in (Pa, Pb):
        arc_at(p, c0, 1.0, P, 16)
        arc_at(p, c0, 1.0, Q, 16)
    p.segment(Pa, Pb, color="series1", width=1.1)
    p.segment(P, Q, color="series3")
    p.right_angle(M, Pb, P)
    p.equal_marks(Pa, M, 1)
    p.equal_marks(M, Pb, 1)
    p.point(Pa, "A", pos="left")
    p.point(Pb, "B", pos="right")
    p.point(P, "P", pos="above")
    p.point(Q, "Q", pos="below")
    p.point(M, "M", pos="below right")
    p.caption = "a segment"

    V = A((0.0, 0.0))
    B, C = pol(-25, 1.0), pol(35, 1.0)
    D = circles_meet(B, dist(B, C), C, dist(B, C))[1]
    if D[0] < 0.5:
        D = circles_meet(B, dist(B, C), C, dist(B, C))[0]
    Mm = (B + C) / 2
    assert abs(ang(V, B, D) - ang(V, D, C)) < 1e-9 and dist(D, V) > dist(Mm, V)
    q.segment(V, pol(-25, 2.0), color="series1", width=1.1)
    q.segment(V, pol(35, 2.0), color="series1", width=1.1)
    q.arc(V, 1.0, -33, 43, color="series2", width=0.5)
    arc_at(q, B, dist(B, C), D, 14)
    arc_at(q, C, dist(B, C), D, 14)
    q.segment(B, C, color="muted", dash="dashed")
    q.segment(V, D, color="series3")
    q.point(V, "A", pos="left")
    q.point(B, "B", pos="below")
    q.point(C, "C", pos="above")
    q.point(Mm, "M", pos="above left")
    q.point(D, "D", pos="right")
    q.caption = "an angle"


ALT_CNS_PERP_PARALLEL = ("(a) Line l, P above; an arc about P cuts l at A and B, small arcs cross at Q below, PQ is "
                         "perpendicular to l at F. (b) Lines l and n, n through P; m is perpendicular to l at F and "
                         "to n at P.")


@figure("s16-cns-perp-parallel", size=(4.6, 1.9), panels=2, alt=ALT_CNS_PERP_PARALLEL)
def perp_parallel(p, q):
    P = A((0.3, 0.8))
    l0, l1 = A((-1.0, 0.0)), A((1.6, 0.0))
    Pa, Pb = line_circle(l0, l1, P, 1.05)
    Q = circles_meet(Pa, 1.0, Pb, 1.0)[1]
    F = intersect_lines(P, Q - P, l0, l1 - l0)
    assert abs(float((Q - P) @ (l1 - l0))) < 1e-9 and Q[1] < 0
    p.segment(l0, l1, color="series1", width=1.1)
    p.label(l1, r"\ell", pos="above")
    p.arc(P, 1.05, 225, 315, color="series2", width=0.5)
    arc_at(p, Pa, 1.0, Q, 14)
    arc_at(p, Pb, 1.0, Q, 14)
    p.segment(P, Q, color="series3")
    p.right_angle(F, l1, P)
    p.point(P, "P", pos="above")
    p.point(Pa, "A", pos="above left")
    p.point(Pb, "B", pos="above right")
    p.point(Q, "Q", pos="below")
    p.point(F, "F", pos="below right")
    p.caption = r"the perpendicular from $P$"

    F2 = A((0.3, 0.0))
    q.segment(l0, l1, color="series1", width=1.1)
    q.label(l1, r"\ell", pos="above")
    q.segment(F2 - A((0, 0.3)), P + A((0, 0.4)), color="muted")
    q.label(P + A((0, 0.4)), "m", pos="right")
    q.segment(A((-1.0, P[1])), A((1.6, P[1])), color="series3", width=1.1)
    q.label(A((1.6, P[1])), "n", pos="above")
    q.right_angle(F2, l1, P)
    q.right_angle(P, A((1.6, P[1])), F2)
    q.point(P, "P", pos="above left")
    q.point(F2, "F", pos="below left")
    q.caption = r"the parallel through $P$"


ALT_CNS_TANGENTS = ("A circle about O at the left, P to the right. The dashed circle on OP, centre M, cuts it at T1 "
                    "above and T2 below. Right-angle marks at T1 and T2 lie between OT1, OT2 and the lines from P "
                    "through T1 and T2.")


@figure("s16-cns-tangents", size=(3.6, 2.0), alt=ALT_CNS_TANGENTS)
def tangents(c):
    O, P = A((0.0, 0.0)), A((2.4, 0.0))
    M = (O + P) / 2
    T1, T2 = circles_meet(O, 1.0, M, 1.2)
    for T in (T1, T2):
        assert abs(ang(T, O, P) - 90) < 1e-9
    c.circle(O, 1.0, color="series1")
    c.circle(M, 1.2, color="muted", dash="dashed")
    c.segment(O, P, color="muted")
    for T, nm, ps in ((T1, "T_1", "above"), (T2, "T_2", "below")):
        c.segment(P, P + 1.25 * (T - P), color="series3", width=1.1)
        c.segment(O, T, color="series2")
        c.right_angle(T, O, P)
        c.point(T, nm, pos=ps)
    c.point(O, "O", pos="left")
    c.point(M, "M", pos="below")
    c.point(P, "P", pos="right")


ALT_CNS_SSA = ("A horizontal ray from A and AB, marked 10, at an angle marked 30 degrees. Dashed BF, marked 5, "
               "meets the ray at F at a right angle. An arc about B cuts the ray at C1 and C2; BC1 and BC2 are "
               "drawn, BC2 marked 7.")


@figure("s16-cns-ssa", size=(3.8, 1.9), alt=ALT_CNS_SSA)
def ssa(c):
    k = 0.17
    Pa = A((0.0, 0.0))
    B = pol(30, 10 * k)
    C1, C2 = line_circle(Pa, A((1.0, 0.0)), B, 7 * k)
    F = A((B[0], 0.0))
    assert abs(dist(B, F) - 5 * k) < 1e-12 and 0 < C1[0] < C2[0]
    assert abs(dist(B, C1) - 7 * k) < 1e-12 and abs(dist(B, C2) - 7 * k) < 1e-12
    c.segment(Pa, A((2.75, 0.0)), color="series1", width=1.1)
    c.segment(Pa, B, color="series1", width=1.1)
    c.arc(B, 7 * k, 200, 340, color="series2", width=0.6)
    c.segment(B, C1, color="series3")
    c.segment(B, C2, color="series3")
    c.segment(B, F, color="muted", dash="dashed")
    c.right_angle(F, C2, B)
    c.angle(Pa, A((1.0, 0.0)), B, label=r"30^\circ", r=16)
    c.label((Pa + B) / 2, "10", pos="above left")
    c.label((B + C2) / 2, "7", pos="above right")
    c.label((B + F) / 2, "5", pos="right")
    c.point(Pa, "A", pos="below left")
    c.point(B, "B", pos="above")
    c.point(C1, "C_1", pos="below")
    c.point(C2, "C_2", pos="below")
    c.point(F, "F", pos="below")


ALT_CNS_DIVIDE = ("AB along the bottom and a ray from A rising to the right, with A1 to A5 at equal steps. A5B is "
                  "drawn, and dashed lines from A1 to A4, parallel to A5B, meet AB at B1, B2, B3 and B4.")


@figure("s16-cns-divide", size=(3.6, 1.7), alt=ALT_CNS_DIVIDE)
def divide(c):
    Pa, Pb = A((0.0, 0.0)), A((2.5, 0.0))
    u = pol(32, 0.42)
    pts = [Pa + i * u for i in range(6)]
    c.segment(Pa, Pb, color="series1", width=1.1)
    c.segment(Pa, pts[5] + 0.25 * u, color="muted")
    v = Pb - pts[5]
    for i in range(1, 6):
        Bi = intersect_lines(pts[i], v, Pa, Pb - Pa)
        assert abs(Bi[0] - 0.5 * i) < 1e-9
        c.segment(pts[i], Bi, color="series3" if i == 5 else "series2", dash="solid" if i == 5 else "dashed")
        c.point(pts[i], f"A_{i}", pos="above left")
        if i < 5:
            c.point(Bi, f"B_{i}", pos="below")
    c.point(Pa, "A", pos="below left")
    c.point(Pb, "B", pos="below right")


ALT_CNS_ARITHMETIC = ("(a) Rays from O through A, B and through C, X; AC and BX drawn. Label: OX equals bc over a. "
                      "(b) Semicircle on AB; AH marked a, HB 1; HC, marked square root of a, perpendicular to AB; "
                      "CA, CB drawn.")


@figure("s16-cns-arithmetic", size=(4.8, 1.95), panels=2, alt=ALT_CNS_ARITHMETIC)
def arithmetic(p, q):
    a, b, cc = 0.8, 1.5, 0.7
    O = A((0.0, 0.0))
    u, w = pol(0, 1.0), pol(38, 1.0)
    Pa, Pb, Pc = O + a * u, O + b * u, O + cc * w
    X = intersect_lines(Pb, Pc - Pa, O, w)
    assert abs(dist(O, X) - b * cc / a) < 1e-9
    p.segment(O, O + 1.9 * u, color="series1", width=1.1)
    p.segment(O, O + 1.55 * w, color="series1", width=1.1)
    p.segment(Pa, Pc, color="series2")
    p.segment(Pb, X, color="series3")
    p.point(O, "O", pos="left")
    p.point(Pa, "A", pos="below")
    p.point(Pb, "B", pos="below")
    p.point(Pc, "C", pos="above left")
    p.point(X, "X", pos="above left")
    p.caption = r"$OX = bc / a$"

    aa = 2.2
    Pa2, H, Pb2 = A((0.0, 0.0)), A((aa, 0.0)), A((aa + 1.0, 0.0))
    M = (Pa2 + Pb2) / 2
    R = (aa + 1.0) / 2
    C = A((aa, math.sqrt(R * R - (aa - M[0]) ** 2)))
    assert abs(dist(C, H) - math.sqrt(aa)) < 1e-12 and abs(ang(C, Pa2, Pb2) - 90) < 1e-9
    q.arc(M, R, 0, 180, color="series2")
    q.segment(Pa2, Pb2, color="series1", width=1.1)
    q.segment(H, C, color="series3", width=1.1)
    q.segment(Pa2, C, color="muted")
    q.segment(Pb2, C, color="muted")
    q.right_angle(H, Pb2, C)
    q.label((Pa2 + H) / 2, "a", pos="below")
    q.label((H + Pb2) / 2, "1", pos="below")
    q.label((H + C) / 2, r"\sqrt{a}", pos="right")
    q.point(Pa2, "A", pos="left")
    q.point(H, "H", pos="below")
    q.point(Pb2, "B", pos="right")
    q.point(C, "C", pos="above")
    q.caption = r"$HC = \sqrt{a}$"


ALT_CNS_NEUSIS = ("A circle about O; a horizontal line from D at far left passes O to A on the circle. A line from "
                  "D cuts the circle at C and B. One tick each on DC, CO, OB. Angle at D marked x, angle AOB 3x.")


@figure("s16-cns-neusis", size=(3.6, 1.9), alt=ALT_CNS_NEUSIS)
def neusis(c):
    t = 75.0
    O = A((0.0, 0.0))
    Pa, B = pol(0), pol(t)
    D = A((-2 * math.cos(math.radians(t / 3)), 0.0))
    C = pol(180 - t / 3)
    assert abs(dist(C, D) - 1) < 1e-12 and abs(dist(C, O) - 1) < 1e-12
    cross = (B - D)[0] * (C - D)[1] - (B - D)[1] * (C - D)[0]
    assert abs(cross) < 1e-12 and abs(ang(D, O, B) - t / 3) < 1e-9
    c.circle(O, 1.0, color="series1")
    c.segment(D, Pa, color="muted")
    c.segment(D, B, color="series3", width=1.1)
    c.segment(O, B, color="series2")
    c.segment(O, C, color="series2")
    c.equal_marks(D, C, 1)
    c.equal_marks(O, C, 1)
    c.equal_marks(O, B, 1)
    c.angle(D, O, C, label=r"x", r=20)
    c.angle(O, Pa, B, label=r"3x", r=10)
    c.point(O, "O", pos="below")
    c.point(Pa, "A", pos="right")
    c.point(B, "B", pos="above")
    c.point(C, "C", pos="above left")
    c.point(D, "D", pos="below left")


ALT_CNS_WRONG_TRISECTION = ("A wide triangle ABC, A at the top, BC at the bottom. D and E split BC into three parts "
                            "with one tick each, and AD and AE are drawn. The angles at A are marked 30, 60 and 30 "
                            "degrees, left to right.")


@figure("s16-cns-wrong-trisection", size=(3.4, 1.6), alt=ALT_CNS_WRONG_TRISECTION)
def wrong_trisection(c):
    Pa = A((0.0, 1.0))
    B, C = Pa + pol(210, 2.0), Pa + pol(330, 2.0)
    D, E = B + (C - B) / 3, B + 2 * (C - B) / 3
    x, y = ang(Pa, B, D), ang(Pa, D, E)
    assert abs(x - ang(Pa, E, C)) < 1e-9 and y > x + 20 and abs(2 * x + y - 120) < 1e-9
    c.polygon([Pa, B, C], color="series1", width=1.1)
    c.segment(Pa, D, color="series3")
    c.segment(Pa, E, color="series3")
    for p0, p1 in ((B, D), (D, E), (E, C)):
        c.equal_marks(p0, p1, 1)
    c.label(Pa + 0.62 * unit((B + D) / 2 - Pa), f"{x:.0f}^\\circ", pos="center", size="small")
    c.label(Pa + 0.62 * unit((D + E) / 2 - Pa), f"{y:.0f}^\\circ", pos="center", size="small")
    c.label(Pa + 0.62 * unit((E + C) / 2 - Pa), f"{x:.0f}^\\circ", pos="center", size="small")
    c.point(Pa, "A", pos="above")
    c.point(B, "B", pos="below left")
    c.point(C, "C", pos="below right")
    c.point(D, "D", pos="below")
    c.point(E, "E", pos="below")
