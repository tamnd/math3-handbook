"""S16, Chapter 9: the figures of the chapter on the centres of a triangle.

fig:ctr-opening: the three folds of a paper triangle. (a) An acute triangle: the folds meet inside. (b) A long thin
triangle with an obtuse angle: the lines of the folds meet outside the paper.
fig:ctr-cevians: the segments BD and CE, with D on the side AC and E on the side AB, cross at a point I.
fig:ctr-circumcentre: the perpendicular bisectors and the circle through A, B, C for (a) an acute, (b) a right and
(c) an obtuse triangle.
fig:ctr-incentre: the bisectors of the three angles meet at I; the feet X, Y, Z of the perpendiculars from I, and the
circle about I through them.
fig:ctr-centroid: the medians AD, BE, CF meet at G; the triangles GFE and GCB are similar with the ratio 1 : 2.
fig:ctr-orthocentre: the lines through A, B, C parallel to the opposite sides make the triangle A'B'C'; the
altitudes of ABC are the perpendicular bisectors of A'B'C'.
fig:ctr-euler: O, G and H on one line with GH = 2 OG; the triangles AGH and DGO.
fig:ctr-nine-point: the midpoints of the sides, the feet of the altitudes and the midpoints of AH, BH, CH lie on
one circle about the midpoint N of OH.

Method: the points are computed in the plane with numpy; check() tests the facts that the captions state.
"""
import math

import numpy as np

from mhb.figlib import figure
from mhb.figlib.geom import A, intersect_lines, orient, perp, unit


def check(ok: bool, what: str):
    if not ok:
        raise AssertionError(what)


def dist(p, q) -> float:
    return float(np.linalg.norm(A(q) - A(p)))


def foot(p, a, b):
    a, b, p = A(a), A(b), A(p)
    d = b - a
    return a + float((p - a) @ d) / float(d @ d) * d


def circumcentre(a, b, c):
    a, b, c = A(a), A(b), A(c)
    return intersect_lines((a + b) / 2, perp(b - a), (b + c) / 2, perp(c - b))


def incentre(a, b, c):
    a, b, c = A(a), A(b), A(c)
    la, lb, lc = dist(b, c), dist(c, a), dist(a, b)
    return (la * a + lb * b + lc * c) / (la + lb + lc)


def orthocentre(a, b, c):
    a, b, c = A(a), A(b), A(c)
    return intersect_lines(a, perp(c - b), b, perp(c - a))


def is_perp(u, v) -> bool:
    return abs(float(A(u) @ A(v))) < 1e-9


def mark(c, v, a, b, **kw):
    """The angle mark at v between the rays toward a and b, whichever way is less than 180 degrees."""
    if orient(v, a, b) > 0:
        c.angle(v, a, b, **kw)
    else:
        c.angle(v, b, a, **kw)


def right(c, v, a, b, **kw):
    """The right-angle mark at v between the rays toward a and b."""
    if orient(v, a, b) > 0:
        c.right_angle(v, a, b, **kw)
    else:
        c.right_angle(v, b, a, **kw)


def name(c, pts):
    for p, n, pos in pts:
        c.point(p, n, pos=pos)


def folds(c, P, Q, R, out: bool):
    """The paper triangle PQR and the three lines through a vertex at right angles to the opposite side."""
    H = orthocentre(P, Q, R)
    c.region([P, Q, R], color="series1", k=0.88)
    c.polygon([P, Q, R])
    for v, s, t in ((P, Q, R), (Q, R, P), (R, P, Q)):
        F = foot(v, s, t)
        check(is_perp(F - v, t - s), "fold at right angles")
        check(abs(orient(v, F, H)) < 1e-9, "H on the fold")
        if out:
            near = s if dist(F, s) < dist(F, t) else t
            if dist(F, near) > 1e-9 and float((F - s) @ (t - s)) * float((F - t) @ (s - t)) < 0:
                c.segment(near, F, color="muted", dash="dotted")
        ends = [v, F, H]
        lo = min(ends, key=lambda p: float(p @ unit(v - F)))
        hi = max(ends, key=lambda p: float(p @ unit(v - F)))
        c.segment(lo - 0.12 * unit(hi - lo), hi + 0.12 * unit(hi - lo), color="series2", dash="dashed")
        right(c, F, v, t if dist(F, t) > dist(F, s) else s, color="series2")
    return H


ALT_CTR_OPENING = ("Two shaded paper triangles with dashed folds. (a) Acute: the folds cross at H inside. (b) "
                   "Obtuse, long and thin: dotted segments extend the two short sides, and the folds meet at H far "
                   "above the triangle.")


@figure("s16-ctr-opening", size=(4.6, 2.2), panels=2, ratios=(1.0, 1.0), alt=ALT_CTR_OPENING)
def opening(a, b):
    P, Q, R = A((0.0, 0.0)), A((2.2, 0.0)), A((0.8, 1.7))
    H = folds(a, P, Q, R, out=False)
    check(orient(P, Q, H) > 0 and orient(Q, R, H) > 0 and orient(R, P, H) > 0, "H inside the acute triangle")
    a.point(H, "H", pos="right", color="series2", halo=True)   # three folds meet at H: the label is on a white box
    a.caption = "acute"
    P, Q, R = A((0.0, 0.0)), A((2.4, 0.0)), A((0.45, 0.4))
    check(float((P - R) @ (Q - R)) < 0, "obtuse angle")
    H = folds(b, P, Q, R, out=True)
    check(orient(P, Q, H) > 0 and orient(Q, R, H) < 0, "H outside the obtuse triangle")
    b.point(H, "H", pos=0, color="series2")
    b.caption = "obtuse"


ALT_CTR_CEVIANS = ("The triangle ABC with A at the top, B at the bottom left and C at the bottom right. The point D "
                   "is on AC and E is on AB. The segments BD and CE, drawn in two colours, cross at I inside the "
                   "triangle.")


@figure("s16-ctr-cevians", size=(2.6, 1.6), alt=ALT_CTR_CEVIANS)
def cevians(c):
    Pa, Pb, Pc = A((0.7, 1.5)), A((0.0, 0.0)), A((2.6, 0.0))
    D = Pa + 0.45 * (Pc - Pa)
    E = Pa + 0.55 * (Pb - Pa)
    Ii = intersect_lines(Pb, D - Pb, Pc, E - Pc)
    s = float((Ii - Pb) @ (D - Pb)) / float((D - Pb) @ (D - Pb))
    t = float((Ii - Pc) @ (E - Pc)) / float((E - Pc) @ (E - Pc))
    check(0 < s < 1 and 0 < t < 1, "I inside both segments")
    c.polygon([Pa, Pb, Pc])
    c.segment(Pb, D, color="series1")
    c.segment(Pc, E, color="series2")
    name(c, ((Pa, "A", "above"), (Pb, "B", "below left"), (Pc, "C", "below right"), (D, "D", "above right"),
             (E, "E", "left"), (Ii, "I", "below")))


def bisector_line(c, P, Q, M, O):
    """The perpendicular bisector of PQ through its midpoint M, drawn far enough to pass O."""
    u = unit(perp(Q - P))
    if dist(M, O) < 1e-9:
        c.segment(M - 0.35 * u, M + 0.35 * u, color="series2", dash="dashed")
        return
    w = unit(O - M)
    c.segment(M - 0.25 * w, O + 0.25 * w, color="series2", dash="dashed")


ALT_CTR_CIRCUMCENTRE = ("Three triangles in their circles, with dashed bisectors meeting at O. (a) O inside. (b) AB "
                        "a horizontal diameter, C on the upper arc, O on AB. (c) AB a horizontal chord, C below it, "
                        "O above AB.")


@figure("s16-ctr-circumcentre", size=(5.2, 2.0), panels=3, alt=ALT_CTR_CIRCUMCENTRE)
def circumcentre_fig(a, b, cc):
    r = 0.9
    for cv, angles, cap in ((a, (210, 330, 100), "acute"), (b, (180, 0, 118), "right"),
                            (cc, (200, 340, 252), "obtuse")):
        Pa, Pb, Pc = (A((r * math.cos(math.radians(t)), r * math.sin(math.radians(t)))) for t in angles)
        O = circumcentre(Pa, Pb, Pc)
        check(dist(O, (0, 0)) < 1e-9, "O is the centre")
        for p in (Pa, Pb, Pc):
            check(abs(dist(O, p) - r) < 1e-9, "OA = OB = OC")
        cv.circle(O, r, color="series1")
        cv.polygon([Pa, Pb, Pc])
        for P, Q in ((Pa, Pb), (Pb, Pc), (Pc, Pa)):
            M = (P + Q) / 2
            bisector_line(cv, P, Q, M, O)
        cv.point(O, "O", pos={"acute": 122, "right": 210, "obtuse": 0}[cap], color="series2",
                 gap=5)   # clear of the bisectors through O
        name(cv, ((Pa, "A", "left"), (Pb, "B", "right"), (Pc, "C", "above" if cap != "obtuse" else "below")))
        cv.caption = cap
    check(abs(float((A((-r, 0)) - A((r * math.cos(math.radians(118)), r * math.sin(math.radians(118))))) @
                    (A((r, 0)) - A((r * math.cos(math.radians(118)), r * math.sin(math.radians(118))))))) < 1e-9,
          "right angle at C in (b)")


ALT_CTR_INCENTRE = ("The triangle ABC; dashed bisectors meet at I, with arcs on the equal halves at B and C. "
                    "Segments from I meet BC at X, CA at Y and AB at Z at right angles; the circle about I passes "
                    "through them.")


@figure("s16-ctr-incentre", size=(3.0, 1.95), alt=ALT_CTR_INCENTRE)
def incentre_fig(c):
    Pa, Pb, Pc = A((0.9, 1.9)), A((0.0, 0.0)), A((3.0, 0.0))
    Ii = incentre(Pa, Pb, Pc)
    X, Y, Z = foot(Ii, Pb, Pc), foot(Ii, Pc, Pa), foot(Ii, Pa, Pb)
    rr = dist(Ii, X)
    check(abs(dist(Ii, Y) - rr) < 1e-9 and abs(dist(Ii, Z) - rr) < 1e-9, "IX = IY = IZ")
    c.circle(Ii, rr, color="series1")
    c.polygon([Pa, Pb, Pc])
    for v in (Pa, Pb, Pc):
        c.segment(v, Ii + 0.25 * unit(Ii - v), color="series2", dash="dashed")
    for F, s in ((X, Pc), (Y, Pa), (Z, Pb)):
        c.segment(Ii, F, color="series1")
        right(c, F, Ii, s, color="series1")
    mark(c, Pb, Pc, Ii, r=13, color="series2")
    mark(c, Pb, Ii, Pa, r=15, color="series2")
    mark(c, Pc, Pa, Ii, r=13, color="series3")
    mark(c, Pc, Ii, Pb, r=15, color="series3")
    name(c, ((Pa, "A", "above"), (Pb, "B", "below left"), (Pc, "C", "below right"), (Ii, "I", 240),
             (X, "X", "below"), (Y, "Y", "above right"), (Z, "Z", "above left")))


ALT_CTR_CENTROID = ("ABC with the midpoints D of BC, E of CA and F of AB; one, two and three ticks mark the halves "
                    "of AB, CA and BC. The medians meet at G; FE is drawn; GFE above G and GBC below are shaded.")


@figure("s16-ctr-centroid", size=(3.0, 1.95), alt=ALT_CTR_CENTROID)
def centroid_fig(c):
    Pa, Pb, Pc = A((0.9, 1.9)), A((0.0, 0.0)), A((3.0, 0.0))
    D, E, F = (Pb + Pc) / 2, (Pc + Pa) / 2, (Pa + Pb) / 2
    G = (Pa + Pb + Pc) / 3
    for v, m in ((Pa, D), (Pb, E), (Pc, F)):
        check(abs(orient(v, m, G)) < 1e-9 and abs(dist(v, G) - 2 * dist(G, m)) < 1e-9, "AG = 2 GD")
    check(abs(dist(F, E) - dist(Pb, Pc) / 2) < 1e-9 and abs(orient(F, E, E + Pc - Pb)) < 1e-9, "FE parallel BC")
    c.region([G, F, E], color="series1", k=0.8)
    c.region([G, Pb, Pc], color="series2", k=0.88)
    c.polygon([Pa, Pb, Pc])
    c.segment(Pa, D, color="muted")
    c.segment(Pb, E, color="ink")
    c.segment(Pc, F, color="ink")
    c.segment(F, E, color="series1")
    for p, q in ((Pa, F), (F, Pb)):
        c.equal_marks(p, q, 1)
    for p, q in ((Pa, E), (E, Pc)):
        c.equal_marks(p, q, 2)
    for p, q in ((Pb, D), (D, Pc)):
        c.equal_marks(p, q, 3)
    name(c, ((Pa, "A", "above"), (Pb, "B", "below left"), (Pc, "C", "below right"), (D, "D", "below"),
             (E, "E", "above right"), (F, "F", "above left"), (G, "G", 247)))


ALT_CTR_ORTHOCENTRE = ("A large A'B'C', C'B' on top, A' at the bottom, holds ABC with A on C'B', B on C'A', C on "
                       "B'A'; one, two and three ticks mark the equal halves. Dashed altitudes, with right-angle "
                       "marks at A, B and C, meet at H inside ABC.")


@figure("s16-ctr-orthocentre", size=(3.4, 2.2), alt=ALT_CTR_ORTHOCENTRE)
def orthocentre_fig(c):
    Pa, Pb, Pc = A((1.15, 1.3)), A((0.0, 0.0)), A((2.0, 0.0))
    Qa, Qb, Qc = Pb + Pc - Pa, Pa + Pc - Pb, Pa + Pb - Pc
    for v, s, t in ((Pa, Qb, Qc), (Pb, Qa, Qc), (Pc, Qa, Qb)):
        check(dist((s + t) / 2, v) < 1e-9, "each vertex is the midpoint of a side of A'B'C'")
    H = orthocentre(Pa, Pb, Pc)
    O2 = circumcentre(Qa, Qb, Qc)
    check(dist(H, O2) < 1e-9, "H is the circumcentre of A'B'C'")
    c.polygon([Qa, Qb, Qc], color="series1")
    c.polygon([Pa, Pb, Pc])
    for v, s, t, big in ((Pa, Pb, Pc, (Qb, Qc)), (Pb, Pc, Pa, (Qa, Qc)), (Pc, Pa, Pb, (Qa, Qb))):
        F = foot(v, s, t)
        check(is_perp(F - v, big[1] - big[0]), "altitude perpendicular to the big side")
        pts = [v, F, H]
        u = unit(v - F)
        lo = min(pts, key=lambda p: float(p @ u))
        hi = max(pts, key=lambda p: float(p @ u))
        c.segment(lo - 0.12 * u, hi + 0.12 * u, color="series2", dash="dashed")
        right(c, v, big[0], H, color="series2")
        c.equal_marks(v, big[0], 1 if v is Pa else 2 if v is Pb else 3, color="series1")
        c.equal_marks(v, big[1], 1 if v is Pa else 2 if v is Pb else 3, color="series1")
    c.point(H, "H", pos="right", color="series2")
    name(c, ((Pa, "A", "above"), (Pb, "B", "left"), (Pc, "C", "right"), (Qa, "A'", "below"),
             (Qb, "B'", "above right"), (Qc, "C'", "above left")))


ALT_CTR_EULER = ("ABC with D on BC and AD drawn. Two dashed lines stand at right angles on BC, one up to A, one up "
                 "from D. A line crosses through H on the first, G on AD and O on the second; AGH and DGO are "
                 "shaded.")


@figure("s16-ctr-euler", size=(3.4, 2.2), alt=ALT_CTR_EULER)
def euler_fig(c):
    Pa, Pb, Pc = A((0.75, 2.0)), A((0.0, 0.0)), A((3.0, 0.0))
    O, H = circumcentre(Pa, Pb, Pc), orthocentre(Pa, Pb, Pc)
    G = (Pa + Pb + Pc) / 3
    D = (Pb + Pc) / 2
    check(abs(orient(O, G, H)) < 1e-9 and abs(dist(G, H) - 2 * dist(O, G)) < 1e-9, "GH = 2 OG")
    check(is_perp(H - Pa, Pc - Pb) and is_perp(O - D, Pc - Pb), "AH and DO perpendicular to BC")
    u = unit(H - O)
    c.segment(O - 0.5 * u, H + 0.5 * u, color="series1")
    c.region([Pa, G, H], color="series2", k=0.85)
    c.region([D, G, O], color="series2", k=0.85)
    c.polygon([Pa, Pb, Pc])
    c.segment(Pa, D, color="muted")
    c.segment(Pa, foot(Pa, Pb, Pc), color="series2", dash="dashed")
    c.segment(D, O + 0.25 * unit(O - D), color="series2", dash="dashed")
    right(c, foot(Pa, Pb, Pc), Pa, Pc, color="series2")
    right(c, D, O, Pc, color="series2")
    name(c, ((Pa, "A", "above"), (Pb, "B", "below left"), (Pc, "C", "below right"), (D, "D", "below")))
    # Each name sits in a free angle between the Euler line and the other line through its point.
    for p, n, pos in ((O, "O", 35), (G, "G", 225), (H, "H", 115)):
        c.point(p, n, pos=pos, color="series1")


ALT_CTR_NINE_POINT = ("Triangle ABC, A at the top, B and C at the bottom. The dashed altitudes meet at H. The "
                      "segment HO has N at its middle. A circle about N passes through 9 dots: blue at the "
                      "midpoints of the sides, orange at the feet of the altitudes, green halfway from H to each "
                      "vertex.")


@figure("s16-ctr-nine-point", size=(3.4, 2.3), alt=ALT_CTR_NINE_POINT)
def nine_point_fig(c):
    Pa, Pb, Pc = A((0.75, 2.0)), A((0.0, 0.0)), A((3.0, 0.0))
    O, H = circumcentre(Pa, Pb, Pc), orthocentre(Pa, Pb, Pc)
    N = (O + H) / 2
    R = dist(O, Pa)
    mids = [(Pb + Pc) / 2, (Pc + Pa) / 2, (Pa + Pb) / 2]
    feet = [foot(Pa, Pb, Pc), foot(Pb, Pc, Pa), foot(Pc, Pa, Pb)]
    halves = [(Pa + H) / 2, (Pb + H) / 2, (Pc + H) / 2]
    for p in mids + feet + halves:
        check(abs(dist(N, p) - R / 2) < 1e-9, "nine points on the circle of radius R/2 about N")
    c.circle(N, R / 2, color="series1")
    c.polygon([Pa, Pb, Pc])
    for v, F in zip((Pa, Pb, Pc), feet):
        c.segment(v, F, color="muted", dash="dashed")
    c.segment(O, H, color="muted")
    for p in mids:
        c.point(p, color="series1")
    for p in feet:
        c.point(p, color="series2")
    for p in halves:
        c.point(p, color="series3")
    name(c, ((Pa, "A", "above"), (Pb, "B", "below left"), (Pc, "C", "below right"), (O, "O", "above right"),
             (N, "N", "below")))
    c.point(H, "H", pos=125, gap=5)   # clear of the dashed altitude that comes in from the left
