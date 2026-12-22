"""S16, Chapter 8: the figures of the chapter on circles, chords, tangents and the inscribed angle.

fig:cir-opening: a chord AB, three points C1, C2, C3 above it that see it at 50 degrees, and D below it at 130 degrees.
fig:cir-chord: (a) the chord AB, its central angle and its midpoint M, with OM perpendicular to AB; (b) X between A and B
  inside the circle, Y beyond B outside it.
fig:cir-three-points: the perpendicular bisectors m of AB and n of BC meet at the centre O.
fig:cir-tangent: (a) a line perpendicular to OP at P, and a point Q of it outside; (b) a line not perpendicular to OP, the
  foot F, and the second point Q with FQ = FP.
fig:cir-equal-tangents: the two tangents PA and PB from P, and the kite OAPB.
fig:cir-inscribed: the three cases of the inscribed angle theorem: (a) O on the arm CB; (b) O inside the angle, with the
  base angles x, y, z; (c) O outside the angle, with the diameter CD.
fig:cir-far-side: C on the far side of AB from O, X where CO crosses AB, and D.
fig:cir-same-arc: (a) equal angles at C and D on the same arc; (b) the right angle in a semicircle.
fig:cir-cyclic: (a) a cyclic quadrilateral ABCD; (b) the converse, with C outside and C' between M and C.
fig:cir-tangent-chord: the tangent AT, the chord AB, the inscribed angle at C, and the base angle z of OAB.
fig:cir-power: (a) crossing chords; (b) two secants from P; (c) a tangent and a secant from P.
fig:cir-all-isosceles: the triangle ABC of the false proof, its circle, the point P, and the feet E and F.

Method: points from coordinates with numpy on circles of radius 1; each function asserts the facts its caption states
(points on the circle, equal angles, products of lengths, the side on which a foot falls).
"""
import math

import numpy as np

from mhb.figlib import figure
from mhb.figlib.geom import A, intersect_lines, perp, unit

O = A((0.0, 0.0))


def on(deg, c=O, r=1.0):
    return A((c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg))))


def dist(p, q):
    return float(np.linalg.norm(A(p) - A(q)))


def ang(v, a, b):
    u, w = A(a) - A(v), A(b) - A(v)
    return math.degrees(math.acos(float(u @ w) / (np.linalg.norm(u) * np.linalg.norm(w))))


def foot(p, a, b):
    a, b, p = A(a), A(b), A(p)
    d = b - a
    return a + float((p - a) @ d) / float(d @ d) * d


def side(p, a, b):
    """The sign of p with respect to the line ab."""
    a, b, p = A(a), A(b), A(p)
    return float(np.sign((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])))


def meet(p, q):
    """The two points where the line pq meets the unit circle about O, nearer to p first."""
    p, u = A(p), unit(A(q) - A(p))
    b, c = float(p @ u), float(p @ p) - 1.0
    disc = b * b - c
    assert disc > 0
    t1, t2 = sorted((-b - math.sqrt(disc), -b + math.sqrt(disc)), key=abs)
    return p + t1 * u, p + t2 * u


def mark(cv, v, p, q, **kw):
    """The mark of the angle pvq that is less than 180 degrees."""
    if side(q, v, p) > 0:
        cv.angle(v, p, q, **kw)
    else:
        cv.angle(v, q, p, **kw)


def circle_points(cv, pts, color="ink"):
    """Points of the unit circle, given as (degrees, name); the name is put outside the circle."""
    for deg, name in pts:
        cv.point(on(deg), name, pos=deg, color=color, lcolor="ink")


ALT_CIR_OPENING = ("The chord AB near the bottom of a circle. C1, C2 and C3 on the arc above are each joined to A "
                   "and B, with an arc at each; D on the arc below is joined to A and B, with a wider arc.")


@figure("s16-cir-opening", size=(3.2, 2.6), alt=ALT_CIR_OPENING)
def opening(c):
    cs = [(150, "C_1"), (95, "C_2"), (35, "C_3")]
    d = 270
    c.circle(O, 1.0)
    a, b = 220, 320
    Pa, Pb = on(a), on(b)
    assert abs(ang(O, Pa, Pb) - 100) < 1e-9
    c.segment(Pa, Pb, color="series2")
    for deg, name in cs:
        P = on(deg)
        assert abs(ang(P, Pa, Pb) - 50) < 1e-9
        c.segment(P, Pa, color="series1")
        c.segment(P, Pb, color="series1")
        mark(c, P, Pa, Pb, r=9, color="series1")
    Pd = on(d)
    assert abs(ang(Pd, Pa, Pb) - 130) < 1e-9
    c.segment(Pd, Pa, color="muted")
    c.segment(Pd, Pb, color="muted")
    mark(c, Pd, Pa, Pb, r=6, color="muted")
    circle_points(c, [(a, "A"), (b, "B"), (d, "D")] + cs)


ALT_CIR_CHORD = ("(a) Chord AB below centre O; OA, OB, arc at O; dashed OM perpendicular to AB at M, one tick on AM "
                 "and MB. (b) AB extended past B to Y outside; X on AB; dashed OX, OY.")


@figure("s16-cir-chord", size=(4.5, 2.1), panels=2, alt=ALT_CIR_CHORD)
def chord(p, q):
    Pa, Pb = on(210), on(330)
    M = (Pa + Pb) / 2
    assert abs(float((M - O) @ (Pb - Pa))) < 1e-12
    p.circle(O, 1.0)
    p.segment(Pa, Pb, color="series1", width=1.2)
    p.segment(O, Pa, color="muted")
    p.segment(O, Pb, color="muted")
    p.segment(O, M, color="series2", dash="dashed")
    p.right_angle(M, Pb, O)
    p.angle(O, Pa, Pb, r=9, color="series2")
    p.equal_marks(Pa, M, 1)
    p.equal_marks(M, Pb, 1)
    p.point(O, "O", pos="above")
    p.point(M, "M", pos="below")
    circle_points(p, [(210, "A"), (330, "B")])
    p.caption = "chord and central angle"

    Pa, Pb = on(200), on(320)
    X = Pa + 0.4 * (Pb - Pa)
    Y = Pb + 0.45 * (Pb - Pa)
    assert dist(O, X) < 1 < dist(O, Y)
    q.circle(O, 1.0)
    q.segment(Pa, Y, color="muted")
    q.segment(Pa, Pb, color="series1", width=1.2)
    q.segment(O, X, color="series2", dash="dashed")
    q.segment(O, Y, color="series2", dash="dashed")
    q.point(O, "O", pos="above")
    q.point(X, "X", pos="below")
    q.point(Y, "Y", pos="below right")
    circle_points(q, [(200, "A"), (320, "B")])
    q.caption = r"$X$ inside, $Y$ outside"


ALT_CIR_THREE_POINTS = ("The triangle ABC with the lines m and n crossing AB and BC at right angles at their "
                        "midpoints; one tick marks each half of AB, two each half of BC. m and n meet at O, and a "
                        "dashed circle about O passes through A, B and C.")


@figure("s16-cir-three-points", size=(2.65, 2.4), alt=ALT_CIR_THREE_POINTS)
def three_points(c):
    Pa, Pb, Pc = on(150), on(255), on(15)
    Mab, Mbc = (Pa + Pb) / 2, (Pb + Pc) / 2
    ua, uc = unit(perp(Pb - Pa)), unit(perp(Pc - Pb))
    X = intersect_lines(Mab, ua, Mbc, uc)
    assert dist(X, O) < 1e-9
    c.circle(O, 1.0, color="muted", dash="dashed")
    c.polygon([Pa, Pb, Pc], color="series1")
    for Mx, u, name, ln in ((Mab, ua, "m", 1.05), (Mbc, uc, "n", 1.35)):
        s = 1.0 if float((O - Mx) @ u) > 0 else -1.0
        e = Mx + s * ln * u
        c.segment(Mx - s * 0.25 * u, e, color="series2")
        c.label(e, name, pos="above")
    c.right_angle(Mab, Pb, O)
    c.right_angle(Mbc, Pc, O)
    c.equal_marks(Pa, Mab, 1)
    c.equal_marks(Mab, Pb, 1)
    c.equal_marks(Pb, Mbc, 2)
    c.equal_marks(Mbc, Pc, 2)
    c.point(O, "O", pos=80)                  # above, in the wide angle between m and n
    circle_points(c, [(150, "A"), (255, "B"), (15, "C")])


ALT_CIR_TANGENT = ("(a) Line l touches the circle about O at its lowest point P, with a right-angle mark; dashed OQ "
                   "to Q on l. (b) Slanted l cuts the circle at P and Q; OP, OQ; dashed OF perpendicular to l; one "
                   "tick on PF and FQ.")


@figure("s16-cir-tangent", size=(4.5, 2.1), panels=2, alt=ALT_CIR_TANGENT)
def tangent(a, b):
    P = on(270)
    Q = A((0.9, -1.0))
    assert dist(O, Q) > 1
    a.circle(O, 1.0)
    a.segment((-1.4, -1.0), (1.4, -1.0), color="series1", width=1.2)
    a.label((-1.4, -1.0), r"\ell", pos="above")
    a.segment(O, P, color="series2")
    a.segment(O, Q, color="muted", dash="dashed")
    a.right_angle(P, Q, O)
    a.point(O, "O", pos="above")
    a.point(P, "P", pos="below right")
    a.point(Q, "Q", pos="below")
    a.caption = r"$\ell \perp OP$"

    u = unit(A((math.cos(math.radians(25)), math.sin(math.radians(25)))))
    F = foot(O, P, P + u)
    Q = 2 * F - P
    assert abs(dist(O, Q) - 1) < 1e-12 and abs(dist(F, P) - dist(F, Q)) < 1e-12
    e0, e1 = P - 0.45 * u, Q + 0.4 * u
    b.circle(O, 1.0)
    b.segment(e0, e1, color="series1", width=1.2)
    b.label(e0, r"\ell", pos="above")
    b.segment(O, P, color="series2")
    b.segment(O, Q, color="series2")
    b.segment(O, F, color="muted", dash="dashed")
    b.right_angle(F, Q, O)
    b.equal_marks(P, F, 1)
    b.equal_marks(F, Q, 1)
    b.point(O, "O", pos="above left")
    b.point(P, "P", pos="below")
    b.point(F, "F", pos="below right")
    b.point(Q, "Q", pos="below right")
    b.caption = r"$\ell$ not perpendicular"


ALT_CIR_EQUAL_TANGENTS = ("A circle with centre O and a point P far to the right. The tangents PA and PB, one tick "
                          "each, touch the circle at A above and B below, where the radii OA and OB have "
                          "right-angle marks. Dashed segments join O to P and A to B.")


@figure("s16-cir-equal-tangents", size=(3.2, 2.2), alt=ALT_CIR_EQUAL_TANGENTS)
def equal_tangents(c):
    P = A((2.4, 0.0))
    t = math.degrees(math.acos(1 / 2.4))
    Pa, Pb = on(t), on(-t)
    assert abs(float((Pa - O) @ (P - Pa))) < 1e-12 and abs(float((Pb - O) @ (P - Pb))) < 1e-12
    assert abs(dist(P, Pa) - dist(P, Pb)) < 1e-12
    c.circle(O, 1.0)
    c.segment(P, Pa, color="series1", width=1.2)
    c.segment(P, Pb, color="series1", width=1.2)
    c.segment(O, Pa, color="series2")
    c.segment(O, Pb, color="series2")
    c.segment(O, P, color="muted", dash="dashed")
    c.segment(Pa, Pb, color="muted", dash="dashed")
    c.right_angle(Pa, O, P)
    c.right_angle(Pb, O, P)
    c.equal_marks(P, Pa, 1, color="series1")
    c.equal_marks(P, Pb, 1, color="series1")
    c.point(O, "O", pos="left")
    c.point(P, "P", pos="right")
    circle_points(c, [(t, "A"), (-t, "B")])


ALT_CIR_INSCRIBED = ("(a) O on CB; CA, OA drawn; angles at A and C marked x, angle AOB 2x. (b) AB and radii OA, OB, "
                     "OC; base angles of OAB, OAC, OBC marked z, y, x. (c) Radii OA, OB and dashed diameter CD.")


@figure("s16-cir-inscribed", size=(5.3, 2.0), panels=3, alt=ALT_CIR_INSCRIBED)
def inscribed(a, b, c):
    # (a) O on the arm CB.
    C, B, Pa = on(225), on(45), on(120)
    assert dist(O, (C + B) / 2) < 1e-12
    x = ang(C, Pa, B)
    assert abs(ang(O, Pa, B) - 2 * x) < 1e-9 and abs(ang(Pa, C, O) - x) < 1e-9
    a.circle(O, 1.0)
    a.segment(C, Pa, color="series1")
    a.segment(C, B, color="series1")
    a.segment(O, Pa, color="series2")
    mark(a, C, Pa, B, r=10, color="series1", label="x")
    mark(a, Pa, C, O, r=10, color="series1", label="x")
    mark(a, O, Pa, B, r=7, color="series2", label="2x")
    a.point(O, "O", pos="below right")
    circle_points(a, [(225, "C"), (45, "B"), (120, "A")])
    a.caption = "centre on an arm"

    # (b) O inside the angle and inside the triangle.
    C, Pa, B = on(265), on(150), on(30)
    for v, p, q in ((C, Pa, B), (Pa, B, C), (B, C, Pa)):
        assert side(O, p, q) == side(v, p, q)
    x, y, z = ang(B, C, O), ang(C, Pa, O), ang(Pa, B, O)
    assert abs(ang(C, Pa, B) - (x + y)) < 1e-9 and abs(ang(O, Pa, B) - (180 - 2 * z)) < 1e-9
    assert abs(ang(C, Pa, B) - ang(O, Pa, B) / 2) < 1e-9
    b.circle(O, 1.0)
    b.polygon([Pa, B, C], color="series1")
    for V in (Pa, B, C):
        b.segment(O, V, color="series2")
    mark(b, C, B, O, r=11)
    mark(b, B, C, O, r=11, label="x")
    mark(b, C, O, Pa, r=15, label="y")
    mark(b, Pa, C, O, r=11, label="y")
    mark(b, Pa, O, B, r=11)
    mark(b, B, O, Pa, r=11)
    # The narrow angles x at C and z at A and B get their letters further out along the bisector, clear of both arms.
    for v, p, q, n in ((C, B, O, "x"), (Pa, O, B, "z"), (B, O, Pa, "z")):
        w = unit(unit(p - v) + unit(q - v))
        b.label(v + 0.4 * w, n, pos="center")
    b.point(O, "O", pos="above")
    circle_points(b, [(265, "C"), (150, "A"), (30, "B")])
    b.caption = "centre inside"

    # (c) O outside the angle; D opposite C.
    C, D, Pa, B = on(250), on(70), on(165), on(110)
    assert side(Pa, C, D) == side(B, C, D) and ang(C, B, D) < ang(C, Pa, D)
    assert side(O, Pa, B) == side(C, Pa, B)
    assert not (side(O, C, Pa) == side(B, C, Pa) and side(O, C, B) == side(Pa, C, B))
    assert abs(ang(C, Pa, B) - ang(O, Pa, B) / 2) < 1e-9
    c.circle(O, 1.0)
    c.segment(C, Pa, color="series1")
    c.segment(C, B, color="series1")
    c.segment(C, D, color="muted", dash="dashed")
    c.segment(O, Pa, color="series2")
    c.segment(O, B, color="series2")
    mark(c, C, Pa, B, r=14, color="series1")
    mark(c, O, Pa, B, r=8, color="series2")
    c.point(O, "O", pos="right")
    circle_points(c, [(250, "C"), (70, "D"), (165, "A"), (110, "B")])
    c.caption = "centre outside"


ALT_CIR_FAR_SIDE = ("A circle about O with the chord AB below O and C on the circle below AB. CA and CB, with an "
                    "arc at C, and the radii OA and OB are drawn. The dashed diameter CD, D at the top, crosses AB "
                    "at X.")


@figure("s16-cir-far-side", size=(2.2, 2.4), alt=ALT_CIR_FAR_SIDE)
def far_side(c):
    Pa, B, C, D = on(205), on(335), on(285), on(105)
    assert side(C, Pa, B) != side(O, Pa, B)
    X = intersect_lines(C, D - C, Pa, B - Pa)
    assert 0 < float((X - C) @ (O - C)) < float((O - C) @ (O - C))
    assert abs(ang(C, Pa, B) - (180 - ang(O, Pa, B) / 2)) < 1e-9
    c.circle(O, 1.0)
    c.segment(Pa, B, color="muted")
    c.segment(C, Pa, color="series1")
    c.segment(C, B, color="series1")
    c.segment(C, D, color="muted", dash="dashed")
    c.segment(O, Pa, color="series2")
    c.segment(O, B, color="series2")
    mark(c, C, B, Pa, r=8, color="series1")
    c.point(O, "O", pos="above left")
    c.point(X, "X", pos="above left")
    circle_points(c, [(205, "A"), (335, "B"), (285, "C"), (105, "D")])


ALT_CIR_SAME_ARC = ("(a) The chord AB, with C and D above it each joined to A and B, an arc at C and at D. (b) The "
                    "diameter AB through the centre O, with C above joined to A and B and a right-angle mark at C.")


@figure("s16-cir-same-arc", size=(4.5, 2.1), panels=2, alt=ALT_CIR_SAME_ARC)
def same_arc(p, q):
    Pa, Pb, C, D = on(215), on(325), on(125), on(55)
    assert abs(ang(C, Pa, Pb) - ang(D, Pa, Pb)) < 1e-9
    p.circle(O, 1.0)
    p.segment(Pa, Pb, color="muted")
    for V in (C, D):
        p.segment(V, Pa, color="series1")
        p.segment(V, Pb, color="series1")
        mark(p, V, Pa, Pb, r=10, color="series1")
    circle_points(p, [(215, "A"), (325, "B"), (125, "C"), (55, "D")])
    p.caption = "the same arc"

    Pa, Pb, C = on(180), on(0), on(60)
    assert abs(ang(C, Pa, Pb) - 90) < 1e-9
    q.circle(O, 1.0)
    q.segment(Pa, Pb, color="series2", width=1.2)
    q.segment(C, Pa, color="series1")
    q.segment(C, Pb, color="series1")
    q.right_angle(C, Pa, Pb)
    q.point(O, "O", pos="below")
    circle_points(q, [(180, "A"), (0, "B"), (60, "C")])
    q.caption = "a semicircle"


ALT_CIR_CYCLIC = ("(a) ABCD on a circle, A left, C right, arcs at A and C. (b) A circle through A, B, D, C outside "
                  "right; dashed AC and BD cross at M; AC meets the circle at C'; BC', DC' drawn; arcs at C' and C.")


@figure("s16-cir-cyclic", size=(4.5, 2.2), panels=2, alt=ALT_CIR_CYCLIC)
def cyclic(p, q):
    Pa, Pb, Pc, Pd = on(195), on(285), on(5), on(120)
    assert abs(ang(Pa, Pb, Pd) + ang(Pc, Pb, Pd) - 180) < 1e-9
    p.circle(O, 1.0)
    p.polygon([Pa, Pb, Pc, Pd], color="series1")
    mark(p, Pa, Pb, Pd, r=10, color="series1")
    mark(p, Pc, Pb, Pd, r=10, color="series2")
    circle_points(p, [(195, "A"), (285, "B"), (5, "C"), (120, "D")])
    p.caption = "cyclic"

    Pa, Pb, Cp, Pd = on(195), on(285), on(15), on(110)
    M = intersect_lines(Pa, Cp - Pa, Pb, Pd - Pb)
    Pc = M + 1.75 * (Cp - M)
    assert dist(O, M) < 1 < dist(O, Pc) and ang(Cp, Pb, Pd) > ang(Pc, Pb, Pd)
    q.circle(O, 1.0)
    q.polygon([Pa, Pb, Pc, Pd], color="series1")
    q.segment(Pa, Pc, color="muted", dash="dashed")
    q.segment(Pb, Pd, color="muted", dash="dashed")
    q.segment(Pb, Cp, color="series2")
    q.segment(Pd, Cp, color="series2")
    mark(q, Cp, Pb, Pd, r=8, color="series2")
    mark(q, Pc, Pb, Pd, r=12, color="series1")
    q.point(M, "M", pos="above left")
    q.point(Pc, "C", pos="right")
    circle_points(q, [(195, "A"), (285, "B"), (110, "D")])
    q.point(Cp, "C'", pos=-55)
    q.caption = "the converse"


ALT_CIR_TANGENT_CHORD = ("Circle about O, A at the bottom, horizontal tangent at A, T to the right. Inscribed ABC, "
                         "B right, C upper left; OA, OB dashed. Arcs at angle TAB and at C; angle OAB marked z.")


@figure("s16-cir-tangent-chord", size=(2.65, 2.4), alt=ALT_CIR_TANGENT_CHORD)
def tangent_chord(c):
    Pa, Pb, C = on(270), on(20), on(150)
    T = A((1.35, -1.0))
    assert side(T, Pa, Pb) != side(C, Pa, Pb)
    z = ang(Pa, O, Pb)
    assert abs(ang(Pa, T, Pb) - ang(C, Pa, Pb)) < 1e-9 and abs(ang(Pa, T, Pb) - (90 - z)) < 1e-9
    c.circle(O, 1.0)
    c.segment((-1.3, -1.0), T, color="series2", width=1.2)
    c.segment(Pa, Pb, color="series1")
    c.segment(C, Pa, color="series1")
    c.segment(C, Pb, color="series1")
    c.segment(O, Pa, color="muted", dash="dashed")
    c.segment(O, Pb, color="muted", dash="dashed")
    mark(c, Pa, T, Pb, r=12, color="series2")
    mark(c, C, Pa, Pb, r=10, color="series2")
    mark(c, Pa, O, Pb, r=8, color="muted", label="z")
    c.point(O, "O", pos="left")
    c.point(T, "T", pos="below")
    circle_points(c, [(270, "A"), (20, "B"), (150, "C")])


ALT_CIR_POWER = ("(a) Chords AB and CD cross at P; dashed AC, DB; arcs at A and D. (b) Lines from P outside cut the "
                 "circle at C, D and A, B; dashed AD and CB cross. (c) PT touches at T; a line from P cuts at A, B; "
                 "dashed TA, TB.")


@figure("s16-cir-power", size=(5.3, 2.0), panels=3, alt=ALT_CIR_POWER)
def power(a, b, c):
    Pa, Pb, Pc, Pd = on(160), on(-10), on(75), on(250)
    P = intersect_lines(Pa, Pb - Pa, Pc, Pd - Pc)
    assert abs(dist(P, Pa) * dist(P, Pb) - dist(P, Pc) * dist(P, Pd)) < 1e-12
    assert abs(ang(Pa, P, Pc) - ang(Pd, P, Pb)) < 1e-9
    a.circle(O, 1.0)
    a.segment(Pa, Pb, color="ink", width=1.2)
    a.segment(Pc, Pd, color="ink", width=1.2)
    a.segment(Pa, Pc, color="series1", dash="dashed")
    a.segment(Pd, Pb, color="series2", dash="dashed")
    mark(a, Pa, P, Pc, r=9, color="series1")
    mark(a, Pd, Pb, P, r=9, color="series1")
    a.point(P, "P", pos="below right")
    circle_points(a, [(160, "A"), (-10, "B"), (75, "C"), (250, "D")])
    a.caption = "crossing chords"

    P = A((-2.0, 0.35))
    Pa, Pb = meet(P, (0.0, -0.25))
    Pc, Pd = meet(P, (0.0, 0.75))
    assert dist(P, Pa) < dist(P, Pb) and dist(P, Pc) < dist(P, Pd)
    assert abs(dist(P, Pa) * dist(P, Pb) - dist(P, Pc) * dist(P, Pd)) < 1e-12
    b.circle(O, 1.0)
    b.segment(P, Pb, color="ink", width=1.2)
    b.segment(P, Pd, color="ink", width=1.2)
    b.segment(Pa, Pd, color="series1", dash="dashed")
    b.segment(Pc, Pb, color="series2", dash="dashed")
    b.point(P, "P", pos="left")
    # A goes below left: straight out from O it would sit on the secant PA.
    for X, name in ((Pa, "A"), (Pb, "B"), (Pc, "C"), (Pd, "D")):
        b.point(X, name, pos="below left" if name == "A" else math.degrees(math.atan2(X[1], X[0])))
    b.caption = "two secants"

    P = A((-2.0, -0.2))
    d = dist(O, P)
    t = math.degrees(math.atan2(P[1], P[0])) - math.degrees(math.acos(1 / d))
    T = on(t)
    assert abs(float((T - O) @ (P - T))) < 1e-12
    Pa, Pb = meet(P, (0.4, -0.55))
    assert abs(dist(P, T) ** 2 - dist(P, Pa) * dist(P, Pb)) < 1e-12
    c.circle(O, 1.0)
    c.segment(P, T, color="series2", width=1.2)
    c.segment(P, Pb, color="ink", width=1.2)
    c.segment(T, Pa, color="series1", dash="dashed")
    c.segment(T, Pb, color="series1", dash="dashed")
    c.point(P, "P", pos="left")
    for X, name in ((T, "T"), (Pa, "A"), (Pb, "B")):
        c.point(X, name, pos="below left" if name == "A" else math.degrees(math.atan2(X[1], X[0])))
    c.caption = "a tangent and a secant"


ALT_CIR_ALL_ISOSCELES = ("ABC in a circle, A on top; two equal arcs at A; the bisector runs to P on the circle. A "
                         "dashed vertical through P is perpendicular to BC. PB, PC drawn; E on AB extended past B, "
                         "F on AC.")


@figure("s16-cir-all-isosceles", size=(2.65, 2.7), alt=ALT_CIR_ALL_ISOSCELES)
def all_isosceles(c):
    Pa, Pb, Pc = on(115), on(205), on(-25)
    assert abs(dist(Pa, Pb) - dist(Pa, Pc)) > 0.1
    P = on(270)
    assert abs(ang(Pa, Pb, P) - ang(Pa, P, Pc)) < 1e-9 and abs(dist(P, Pb) - dist(P, Pc)) < 1e-12
    E, F = foot(P, Pa, Pb), foot(P, Pa, Pc)
    # E is on the line AB beyond B, and F is between A and C.
    assert float((E - Pb) @ (Pb - Pa)) > 0
    assert 0 < float((F - Pa) @ (Pc - Pa)) < float((Pc - Pa) @ (Pc - Pa))
    Mbc = (Pb + Pc) / 2
    c.circle(O, 1.0, color="muted")
    c.polygon([Pa, Pb, Pc], color="series1")
    c.segment(Pb, E, color="series1", dash="dashed")
    c.segment(Pa, P, color="series2")
    c.segment(on(90), P, color="muted", dash="dashed")
    c.right_angle(Mbc, Pc, P)
    c.segment(P, E, color="ink", dash="dashed")
    c.segment(P, F, color="ink", dash="dashed")
    c.right_angle(E, P, Pb)
    c.right_angle(F, P, Pc)
    c.segment(P, Pb, color="muted")
    c.segment(P, Pc, color="muted")
    mark(c, Pa, Pb, P, r=13, color="series2")
    mark(c, Pa, P, Pc, r=15, color="series2")
    c.point(E, "E", pos="left")
    c.point(F, "F", pos="right")
    circle_points(c, [(115, "A"), (-25, "C"), (270, "P")])
    c.point(Pb, "B", pos="above left")
