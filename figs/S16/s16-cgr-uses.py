"""S16, Chapter 2, fig:cgr-examples, fig:cgr-all-isosceles and fig:cgr-exercises.

fig:cgr-examples: (a) a kite ABCD with AB = AD, CB = CD and the diagonal AC; (b) a triangle ABC with AB = AC, the
points D on AB and E on AC with AD = AE, and the segments BE and CD.
fig:cgr-all-isosceles: the false proof that every triangle is isosceles. (a) The figure as it is usually drawn,
with the meeting point P of the bisector of the angle A and the perpendicular bisector of BC inside the triangle.
(b) The same construction done exactly: P is outside the triangle, E lies on AB extended beyond B and F lies on the
side AC.
fig:cgr-exercises: (a) a quadrilateral ABCD with AB = CD, BC = DA and the diagonal AC; (b) equilateral triangles ABP
and ACQ outside the triangle ABC, with the segments BQ and CP; (c) two triangles KLM and XYZ with marks.

Method: in (b) of fig:cgr-all-isosceles, P is the meeting point of two lines computed with numbers, E and F are the
feet of the perpendiculars from P; check() tests PB = PC and PE = PF, and an assert
tests that exactly one of the feet lies beyond its side.
"""
import math

import numpy as np

from mhb.figlib import FULL, figure

from s16kit_cgr import FILL, FILL2, ang, check, dist, names, tri


def unit(v):
    v = np.asarray(v, float)
    return v / np.hypot(*v)


def foot(p, a, b):
    """The foot of the perpendicular from p to the line ab."""
    p, a, b = (np.asarray(x, float) for x in (p, a, b))
    d = unit(b - a)
    return a + ((p - a) @ d) * d


def meet(p, u, q, v):
    M = np.array([u, -np.asarray(v, float)]).T
    t = np.linalg.solve(M, np.asarray(q, float) - np.asarray(p, float))
    return np.asarray(p, float) + t[0] * np.asarray(u, float)


ALT_CGR_EXAMPLES = ("(a) Kite ABCD, A left, C right; one tick on AB, AD, two on CB, CD. (b) Shaded ABC, A on top; "
                    "one tick on AD, AE, two on DB, EC; BE and CD cross inside.")


@figure("s16-cgr-examples", size=(4.4, 1.7), panels=2, alt=ALT_CGR_EXAMPLES)
def examples(a, b):
    A, B, C, D = (0.0, 0.0), (0.9, 0.6), (2.4, 0.0), (0.9, -0.6)
    a.polygon([A, B, C, D], fill=FILL)
    a.segment(A, C, color="series3")
    a.equal_marks(A, B, 1)
    a.equal_marks(A, D, 1)
    a.equal_marks(C, B, 2)
    a.equal_marks(C, D, 2)
    names(a, {"A": A, "B": B, "C": C, "D": D})
    a.caption = "a kite"
    A, B, C = np.array((1.0, 1.7)), np.array((0.0, 0.0)), np.array((2.0, 0.0))
    D, E = A + 0.45 * (B - A), A + 0.45 * (C - A)
    tri(b, A, B, C, fill=FILL2)
    b.segment(B, E, color="series3")
    b.segment(C, D, color="series3")
    b.equal_marks(A, D, 1)
    b.equal_marks(A, E, 1)
    b.equal_marks(D, B, 2)
    b.equal_marks(E, C, 2)
    names(b, {"A": A, "B": B, "C": C, "D": D, "E": E}, centre=(1.0, 0.7))
    b.caption = "two triangles that overlap"
    check("AD = AE", dist(A, D), dist(A, E))


def isosceles_picture(c, A, B, C, P):
    D = (np.asarray(B) + np.asarray(C)) / 2
    E, F = foot(P, A, B), foot(P, A, C)
    tri(c, A, B, C, fill=FILL)
    for Q, R in ((A, B), (A, C)):
        Y = foot(P, Q, R)
        if dist(Q, Y) > dist(Q, R):
            c.segment(R, Y, color="muted", dash="dashed")
    c.segment(A, P, color="series3")
    c.segment(D, P, color="series3")
    for X in (E, F):
        c.segment(P, X, color="series2")
    c.segment(P, B, color="muted")
    c.segment(P, C, color="muted")
    c.right_angle(E, A, P)
    c.right_angle(F, A, P)
    c.right_angle(D, C, P)
    names(c, {"A": A, "C": C}, centre=(1.3, 0.8))
    c.label(B, "B", pos="above left" if P[1] < 0 else "below left", gap=2)
    c.label(D, "D", pos="below left" if P[1] > 0 else "above right", gap=2)
    c.label(P, "P", pos=300 if P[1] > 0 else "below", gap=3)  # (a): between PD and PC
    c.label(E, "E", pos=180 if E[0] < 1.3 else 0, gap=3)
    c.label(F, "F", pos=0, gap=3)
    return D, E, F


ALT_CGR_ALL_ISOSCELES = ("Each panel: shaded ABC, A on top; AP drawn; PD at a right angle to BC at D; PB and PC; "
                         "perpendiculars from P with feet E and F. (a) E on AB, F on AC. (b) AB extended dashed "
                         "past B to E.")


@figure("s16-cgr-all-isosceles", size=(4.8, 2.4), panels=2, alt=ALT_CGR_ALL_ISOSCELES)
def all_isosceles(a, b):
    A, B, C = np.array((0.7, 2.0)), np.array((0.0, 0.0)), np.array((2.8, 0.0))
    isosceles_picture(a, A, B, C, np.array((1.3, 0.75)))
    a.caption = "as it is usually drawn"
    bis = unit(B - A) + unit(C - A)
    P = meet(A, bis, ((B + C) / 2), (0.0, 1.0))
    D, E, F = isosceles_picture(b, A, B, C, P)
    check("PB = PC", dist(P, B), dist(P, C))
    check("PE = PF", dist(P, E), dist(P, F))
    assert (dist(A, F) > dist(A, C)) != (dist(A, E) > dist(A, B)), "one foot on a side, one beyond"
    b.caption = "drawn exactly"


ALT_CGR_EXERCISES = ("(a) ABCD, diagonal AC; one tick on AB and CD, two on BC and DA. (b) Shaded ABC, ABP at left, "
                     "ACQ upper right; BQ and CP cross. (c) Label: find the matching. KLM: one tick on KL, two on "
                     "LM, arc at L. XYZ: one on ZX, two on ZY, arc at Z.")


@figure("s16-cgr-exercises", size=(FULL, 1.8), panels=3, alt=ALT_CGR_EXERCISES)
def exercises(a, b, c):
    A, B, C, D = (0.0, 0.0), (1.7, 0.0), (2.2, 1.0), (0.5, 1.0)
    a.polygon([A, B, C, D], fill=FILL)
    a.segment(A, C, color="series3")
    a.equal_marks(A, B, 1)
    a.equal_marks(C, D, 1)
    a.equal_marks(B, C, 2)
    a.equal_marks(D, A, 2)
    names(a, {"A": A, "B": B, "C": C, "D": D})
    a.caption = "$AB = CD$, $BC = DA$"
    A, B, C = np.array((0.6, 1.0)), np.array((0.0, 0.0)), np.array((1.6, 0.0))

    def apex(p, q):
        m, d = (p + q) / 2, q - p
        n = np.array((-d[1], d[0])) * math.sqrt(3) / 2
        return m + n
    P = apex(B, A)
    Q = apex(A, C)
    tri(b, A, B, C, fill=FILL2)
    tri(b, A, B, P)
    tri(b, A, C, Q)
    b.segment(B, Q, color="series3")
    b.segment(C, P, color="series3")
    names(b, {"A": A, "B": B, "C": C, "P": P, "Q": Q}, centre=(0.75, 0.6))
    check("AP = AB", dist(A, P), dist(A, B))
    check("AQ = AC", dist(A, Q), dist(A, C))
    b.caption = "equilateral $ABP$ and $ACQ$"
    K, L, M = (0.0, 0.0), (1.2, 0.2), (0.3, 1.0)
    tri(c, K, L, M, fill=FILL)
    c.equal_marks(K, L, 1)
    c.equal_marks(L, M, 2)
    ang(c, L, M, K, 1)
    t = math.radians(150)
    R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    X, Z, Y = (R @ np.array((p[0], -p[1])) + np.array((2.9, 0.9)) for p in (K, L, M))
    check("KL = XZ", dist(K, L), dist(X, Z))
    tri(c, X, Y, Z, fill=FILL2)
    c.equal_marks(X, Z, 1)
    c.equal_marks(Z, Y, 2)
    ang(c, Z, X, Y, 1)
    names(c, {"K": K, "L": L, "M": M})
    names(c, {"X": X, "Y": Y, "Z": Z})
    c.caption = "find the matching"
