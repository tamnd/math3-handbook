"""S16, Chapter 5, the figures of the parallelogram and its special cases.

fig:pgm-opening: (a) a convex quadrilateral ABCD and the quadrilateral PQRS of the midpoints of its sides; (b) the
same for a quadrilateral with a dent at D.
fig:pgm-properties: (a) a parallelogram with the diagonal AC and the two pairs of equal alternate angles; (b) the
diagonals meet at O, and the triangles AOB and COD.
fig:pgm-diagonals: (a) a convex quadrilateral whose diagonals cross at O; (b) a quadrilateral with a dent at D,
whose diagonal BD lies inside and whose diagonal AC (dashed) lies outside.
fig:pgm-tests: (a) diagonals that bisect each other; (b) one pair of sides equal and parallel, with the diagonal AC.
fig:pgm-crossed: four rods, two of length 5 and two of length 3: (a) a parallelogram; (b) a crossed frame with
AB = CD and BC = DA whose sides AB and CD cross.
fig:pgm-family: the diagonals of a rectangle, a rhombus and a square.
fig:pgm-false: (a) an isosceles trapezoid; (b) a kite with sides 2, 2, 4, 4.

Method: the points are numbers; midpoints and crossings are computed, and check() tests each length or angle that
the marks claim. Small chevrons mark parallel sides.
"""
import math

import numpy as np

from mhb.figlib import figure

from s16kit_cgr import FILL, FILL2, ang, check, dist, names


def P(x, y):
    return np.array((x, y), float)


def mid(p, q):
    return (np.asarray(p, float) + np.asarray(q, float)) / 2


def cross(p1, p2, q1, q2):
    """The crossing point of the lines p1p2 and q1q2."""
    d1, d2 = p2 - p1, q2 - q1
    t = np.linalg.solve(np.array([d1, -d2]).T, q1 - p1)[0]
    return p1 + t * d1


def par(c, p, q, n=1, color="ink", s=0.07, at=0.5):
    """n chevrons at the point `at` of the way along pq, pointing from p to q: the mark of parallel sides."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / dist(p, q)
    v = np.array((-u[1], u[0]))
    m = p + at * (q - p)
    for i in range(n):
        tip = m + (i - (n - 1) / 2) * 0.09 * u + 0.04 * u
        c.path([tip - s * u + 0.6 * s * v, tip, tip - s * u - 0.6 * s * v], color=color)


def is_parallel(a, b, c, d):
    u, v = b - a, d - c
    return abs(u[0] * v[1] - u[1] * v[0]) < 1e-9


def quad(c, pts, fill=None, color="ink"):
    c.polygon(list(pts), fill=fill, color=color)


ALT_PGM_OPENING = ("Two quadrilaterals ABCD, A at the bottom left, B at the bottom right. In each, the midpoints P, "
                   "Q, R, S of AB, BC, CD, DA form a shaded quadrilateral. (a) convex. (b) with a dent at D: C is "
                   "at the top, and D lies inside the triangle ABC.")


@figure("s16-pgm-opening", size=(4.4, 1.7), panels=2, alt=ALT_PGM_OPENING)
def opening(a, b):
    for cv, pts in ((a, [P(0, 0), P(2.3, 0.2), P(2.0, 1.5), P(0.4, 1.2)]),
                    (b, [P(0, 0), P(2.4, 0.1), P(1.5, 1.6), P(1.2, 0.6)])):
        A, B, C, D = pts
        quad(cv, pts)
        M = [mid(A, B), mid(B, C), mid(C, D), mid(D, A)]
        quad(cv, M, fill=FILL, color="series1")
        for p in M:
            cv.point(p, r=1.6)
        names(cv, {"A": A, "B": B, "C": C, "D": D}, centre=np.mean(pts, axis=0))
        cen = np.mean(M, axis=0)
        for k, p in zip("PQRS", M):
            # Q goes outside, to the right of BC: inside, the angle of PQRS at Q is too narrow for it.
            pos = "right" if k == "Q" else math.degrees(math.atan2(*(p - cen)[::-1])) + 180
            cv.label(p, k, pos=pos, gap=3.0 if k == "Q" else 5.0, color="series1")
        check("PQ par SR", 0.0, 0.0 if is_parallel(M[0], M[1], M[3], M[2]) else 1.0)
    a.caption = "convex"
    b.caption = "with a dent at $D$"


A0, B0, D0 = P(0, 0), P(2.2, 0), P(0.7, 1.1)
C0 = B0 + D0 - A0


ALT_PGM_PROPERTIES = ("Parallelogram ABCD twice, A at the bottom left, B bottom right. (a) Arrows mark the parallel "
                      "sides. Diagonal AC; one arc at angle BAC and angle DCA, two arcs at angle CAD and angle ACB. "
                      "(b) The diagonals meet at O; one tick on AO and OC, two on BO and OD; triangles AOB and COD "
                      "shaded.")


@figure("s16-pgm-properties", size=(4.4, 1.6), panels=2, alt=ALT_PGM_PROPERTIES)
def properties(a, b):
    A, B, C, D = A0, B0, C0, D0
    quad(a, [A, B, C, D])
    a.polygon([A, B, C], fill=FILL, color=None)
    a.polygon([A, C, D], fill=FILL2, color=None)
    quad(a, [A, B, C, D])
    a.segment(A, C, color="series3")
    par(a, A, B, 1)
    par(a, D, C, 1)
    par(a, A, D, 2)
    par(a, B, C, 2)
    ang(a, A, B, C, 1, r=14)
    ang(a, C, D, A, 1, r=14)
    ang(a, A, C, D, 2, r=9)
    ang(a, C, A, B, 2, r=9)
    names(a, {"A": A, "B": B, "C": C, "D": D})
    O = cross(A, C, B, D)
    quad(b, [A, B, C, D])
    b.polygon([A, O, B], fill=FILL, color=None)
    b.polygon([C, O, D], fill=FILL2, color=None)
    quad(b, [A, B, C, D])
    b.segment(A, C, color="series3")
    b.segment(B, D, color="series3")
    b.equal_marks(A, O, 1)
    b.equal_marks(O, C, 1)
    b.equal_marks(B, O, 2)
    b.equal_marks(O, D, 2)
    names(b, {"A": A, "B": B, "C": C, "D": D})
    b.label(O, "O", pos="below", gap=4)
    check("AO = OC", dist(A, O), dist(O, C))
    check("BO = OD", dist(B, O), dist(O, D))
    check("AB = CD", dist(A, B), dist(C, D))


ALT_PGM_DIAGONALS = ("(a) A shaded convex quadrilateral ABCD, A at the bottom left; its diagonals cross at O. (b) A "
                     "shaded ABCD with a dent at D: A bottom left, B bottom right, C at the top, D pushed in. The "
                     "diagonal BD lies inside the shape; the dashed diagonal AC lies outside it, across the dent.")


@figure("s16-pgm-diagonals", size=(3.6, 1.5), panels=2, alt=ALT_PGM_DIAGONALS)
def diagonals(a, b):
    A, B, C, D = P(0, 0), P(2.0, 0.1), P(1.7, 1.4), P(0.3, 1.1)
    quad(a, [A, B, C, D], fill=FILL)
    a.segment(A, C, color="series3")
    a.segment(B, D, color="series3")
    O = cross(A, C, B, D)
    a.point(O, r=1.6)
    a.label(O, "O", pos="below", gap=4)
    names(a, {"A": A, "B": B, "C": C, "D": D})
    A, B, C, D = P(0, 0), P(2.1, 0.1), P(1.3, 1.5), P(1.0, 0.55)
    quad(b, [A, B, C, D], fill=FILL)
    b.segment(A, C, color="series3", dash="dashed")
    b.segment(B, D, color="series3")
    names(b, {"A": A, "B": B, "C": C}, centre=(1.1, 0.55))
    b.label(D, "D", pos="left", gap=3)


ALT_PGM_TESTS = ("Two parallelograms ABCD, A at the bottom left, B bottom right. (a) The diagonals meet at O; one "
                 "tick on AO and OC, two on BO and OD; arcs at angle AOB and angle COD; those two triangles shaded. "
                 "(b) AB and DC have an arrow and a tick each; diagonal AC, with arcs at angle CAB and angle ACD.")


@figure("s16-pgm-tests", size=(4.4, 1.6), panels=2, alt=ALT_PGM_TESTS)
def tests(a, b):
    O = P(1.1, 0.6)
    u, v = P(1.05, 0.5), P(-0.45, 0.55)
    A, C, B, D = O - u, O + u, O - v, O + v
    a.polygon([A, O, B], fill=FILL, color=None)
    a.polygon([C, O, D], fill=FILL2, color=None)
    quad(a, [A, B, C, D])
    a.segment(A, C, color="series3")
    a.segment(B, D, color="series3")
    a.equal_marks(A, O, 1)
    a.equal_marks(O, C, 1)
    a.equal_marks(B, O, 2)
    a.equal_marks(O, D, 2)
    ang(a, O, A, B, 1, r=8)
    ang(a, O, C, D, 1, r=8)
    names(a, {"A": A, "B": B, "C": C, "D": D}, centre=O)
    a.label(O, "O", pos="right", gap=5)
    A, B, D = P(0, 0), P(2.0, 0), P(0.5, 1.1)
    C = D + (B - A)
    b.polygon([A, B, C], fill=FILL, color=None)
    b.polygon([A, C, D], fill=FILL2, color=None)
    quad(b, [A, B, C, D])
    b.segment(A, C, color="series3")
    par(b, A, B, 1, at=0.3)
    par(b, D, C, 1, at=0.3)
    b.equal_marks(A, B, 1)
    b.equal_marks(D, C, 1)
    ang(b, A, B, C, 1, r=14)
    ang(b, C, D, A, 1, r=14)
    names(b, {"A": A, "B": B, "C": C, "D": D})
    check("AB = DC", dist(A, B), dist(D, C))


ALT_PGM_CROSSED = ("(a) Parallelogram ABCD, A at the bottom left: one tick on AB and DC, two on AD and BC. (b) A "
                   "crossed frame: A at the left, D upper left, B upper right, C at the right. The long rods AB and "
                   "DC, one tick each, cross in the middle; AD and BC have two ticks.")


@figure("s16-pgm-crossed", size=(4.0, 1.5), panels=2, alt=ALT_PGM_CROSSED)
def crossed(a, b):
    A, B = P(0, 0), P(5, 0)
    D = P(3 * math.cos(math.radians(62)), 3 * math.sin(math.radians(62)))
    C = D + (B - A)
    quad(a, [A, B, C, D], fill=FILL)
    for p, q, n in ((A, B, 1), (C, D, 1), (B, C, 2), (D, A, 2)):
        a.equal_marks(p, q, n)
    names(a, {"A": A, "B": B, "C": C, "D": D})
    # the crossed frame: an isosceles trapezoid with legs 3 and diagonals 5 (height h = 2.4), taken in the
    # order A, C, B, D of the trapezoid, so that its long sides are the diagonals of the trapezoid
    h = 2.4
    s = math.sqrt(25 - h * h)          # half the sum of the bases
    d = math.sqrt(9 - h * h)           # half the difference of the bases
    T1, T2 = P(0, 0), P(s + d, 0)
    T3, T4 = P(s, h), P(d, h)          # T1 T2 T3 T4 is the trapezoid
    A, B, C, D = T1, T3, T2, T4
    b.polygon([A, B, C, D], fill=None, color="series2", width=1.2)
    for p, q, n in ((A, B, 1), (C, D, 1), (B, C, 2), (D, A, 2)):
        b.equal_marks(p, q, n, color="series2")
    names(b, {"A": A, "B": B, "C": C, "D": D}, centre=(s / 2 + d / 2, h / 2))
    check("AB = 5", dist(A, B), 5.0)
    check("CD = 5", dist(C, D), 5.0)
    check("BC = 3", dist(B, C), 3.0)
    check("DA = 3", dist(D, A), 3.0)


ALT_PGM_FAMILY = ("Three shapes ABCD with both diagonals, A at the bottom left. (a) rectangle: right angles at the "
                  "corners, one tick on each half diagonal. (b) rhombus: a right angle where the diagonals cross; "
                  "halves of AC one tick, of BD two; equal arcs at A beside AC. (c) square: one tick on each half "
                  "diagonal, a right angle at the crossing.")


@figure("s16-pgm-family", size=(4.6, 1.5), panels=3, alt=ALT_PGM_FAMILY)
def family(a, b, c):
    def diag(cv, A, B, C, D, right=False):
        quad(cv, [A, B, C, D], fill=FILL)
        cv.segment(A, C, color="series3")
        cv.segment(B, D, color="series3")
        O = cross(A, C, B, D)
        for p, q in ((A, O), (O, C)):
            cv.equal_marks(p, q, 1, color="series3")
        n = 1 if abs(dist(A, C) - dist(B, D)) < 1e-9 else 2
        for p, q in ((B, O), (O, D)):
            cv.equal_marks(p, q, n, color="series3")
        if right:
            cv.right_angle(O, C, D, s=5)
        names(cv, {"A": A, "B": B, "C": C, "D": D})
        return O
    A, B, C, D = P(0, 0), P(2.0, 0), P(2.0, 1.1), P(0, 1.1)
    diag(a, A, B, C, D)
    for v, p, q in ((A, B, D), (B, C, A), (C, D, B), (D, A, C)):
        a.right_angle(v, p, q, s=4)
    a.caption = "rectangle"
    check("rect AC = BD", dist(A, C), dist(B, D))
    t = math.radians(60)
    A, B = P(0, 0), P(1.3, 0)
    D = P(1.3 * math.cos(t), 1.3 * math.sin(t))
    C = B + D
    diag(b, A, B, C, D, right=True)
    ang(b, A, B, C, 1, r=9)
    ang(b, A, C, D, 1, r=11)
    b.caption = "rhombus"
    check("rhombus AB = AD", dist(A, B), dist(A, D))
    A, B, C, D = P(0, 0), P(1.2, 0), P(1.2, 1.2), P(0, 1.2)
    diag(c, A, B, C, D, right=True)
    c.caption = "square"


ALT_PGM_FALSE = ("(a) isosceles trapezoid ABCD: long side AB at the bottom, short side DC at the top, arrows on "
                 "both; one tick on AD and BC; diagonals AC and BD. (b) kite KLMN: K left, L top, M far right, N "
                 "bottom; one tick on KL and KN, two on LM and NM; diagonals KM and LN cross at a right angle.")


@figure("s16-pgm-false", size=(4.0, 1.6), panels=2, alt=ALT_PGM_FALSE)
def false(a, b):
    A, B, C, D = P(0, 0), P(2.4, 0), P(1.8, 1.1), P(0.6, 1.1)
    quad(a, [A, B, C, D], fill=FILL)
    a.segment(A, C, color="series3")
    a.segment(B, D, color="series3")
    par(a, A, B, 1)
    par(a, D, C, 1)
    a.equal_marks(A, D, 1)
    a.equal_marks(B, C, 1)
    names(a, {"A": A, "B": B, "C": C, "D": D})
    check("AC = BD", dist(A, C), dist(B, D))
    a.caption = "isosceles trapezoid"
    # kite KLMN: KL = KN = 2, ML = MN = 4, axis KM on the x-axis
    t = math.radians(50)
    K = P(0, 0)
    L, N = P(2 * math.cos(t), 2 * math.sin(t)), P(2 * math.cos(t), -2 * math.sin(t))
    M = P(L[0] + math.sqrt(16 - L[1] ** 2), 0)
    s = 0.5
    K, L, M, N = (s * p for p in (K, L, M, N))
    quad(b, [K, L, M, N], fill=FILL2)
    b.segment(K, M, color="series3")
    b.segment(L, N, color="series3")
    O = cross(K, M, L, N)
    b.right_angle(O, M, L, s=4.5)
    b.equal_marks(K, L, 1)
    b.equal_marks(K, N, 1)
    b.equal_marks(L, M, 2)
    b.equal_marks(N, M, 2)
    names(b, {"K": K, "L": L, "M": M, "N": N})
    check("ML = 2", dist(M, L), 2.0)
    check("KL = 1", dist(K, L), 1.0)
    b.caption = "kite"
