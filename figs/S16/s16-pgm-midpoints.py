"""S16, Chapter 5, the figures of the midpoint theorem, the equal intercepts and Varignon's theorem.

fig:pgm-midpoint: (a) a triangle ABC with the midsegment MN; (b) the proof: P on the ray MN with NP = MN, and the
triangles AMN, CPN, MBC and CPM.
fig:pgm-intercepts: three parallel lines, two transversals t and s, and the segment A1 B3 that crosses the middle
line at its midpoint X.
fig:pgm-divide: a segment AB divided into three equal parts with the ray from A and the parallels to P3 B.
fig:pgm-varignon: a convex quadrilateral, the midpoints P, Q, R, S of its sides, and the diagonal AC.
fig:pgm-exercises: (a) the median AM, its midpoint P and the line BP to Q on AC; (b) a square ABCD with
AE = BF = CG = DH; (c) a quadrilateral with the midpoints P, R of AB, CD and K, L of AC, BD.

Method: the points are numbers; midpoints and crossings are computed, and check() tests the lengths that the marks
claim.
"""
import numpy as np

from mhb.figlib import figure

from s16kit_cgr import FILL, FILL2, check, dist, names


def P(x, y):
    return np.array((x, y), float)


def mid(p, q):
    return (np.asarray(p, float) + np.asarray(q, float)) / 2


def cross(p1, p2, q1, q2):
    """The crossing point of the lines p1p2 and q1q2."""
    d1, d2 = p2 - p1, q2 - q1
    t = np.linalg.solve(np.array([d1, -d2]).T, q1 - p1)[0]
    return p1 + t * d1


def ext(c, p, q, a=0.15, b=0.15, **kw):
    """The segment pq lengthened by a before p and by b after q, as a piece of the line."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / dist(p, q)
    c.segment(p - a * u, q + b * u, **kw)


T = (P(0.9, 1.6), P(0, 0), P(2.4, 0))   # A, B, C


ALT_PGM_MIDPOINT = ("(a) Triangle ABC, A at the top, with M on AB and N on AC; one tick on AM and MB, two on AN and "
                    "NC; segment MN. (b) MN is extended past N to P, with three ticks on MN and NP. Triangles AMN "
                    "and NCP are shaded; segment CP and a dashed segment MC.")


@figure("s16-pgm-midpoint", size=(4.4, 1.7), panels=2, alt=ALT_PGM_MIDPOINT)
def midpoint(a, b):
    A, B, C = T
    M, N = mid(A, B), mid(A, C)
    a.polygon([A, B, C], fill=FILL)
    a.segment(M, N, color="series3", width=1.4)
    a.equal_marks(A, M, 1)
    a.equal_marks(M, B, 1)
    a.equal_marks(A, N, 2)
    a.equal_marks(N, C, 2)
    names(a, {"A": A, "B": B, "C": C})
    a.label(M, "M", pos="left", gap=3)
    a.label(N, "N", pos="right", gap=3)
    Pt = N + (N - M)
    b.polygon([A, M, N], fill=FILL, color=None)
    b.polygon([C, Pt, N], fill=FILL2, color=None)
    b.polygon([A, B, C])
    b.segment(M, Pt, color="series3")
    b.segment(C, Pt, color="series3")
    b.segment(M, C, color="muted", dash="dashed")
    b.equal_marks(M, N, 3)
    b.equal_marks(N, Pt, 3)
    b.equal_marks(A, N, 2)
    b.equal_marks(N, C, 2)
    names(b, {"A": A, "B": B, "C": C}, centre=(1.2, 0.6))
    b.label(M, "M", pos="left", gap=3)
    b.label(N, "N", pos="below left", gap=3)
    b.label(Pt, "P", pos="right", gap=3)
    check("NP = MN", dist(N, Pt), dist(M, N))
    check("MN = BC/2", dist(M, N), dist(B, C) / 2)
    check("CP = MB", dist(C, Pt), dist(M, B))


ALT_PGM_INTERCEPTS = ("Three parallel lines l1, l2, l3, one above the other. Line t at the left crosses them at A1, "
                      "A2, A3, one tick on each piece. Line s at the right crosses them at B1, B2, B3, two ticks on "
                      "each piece. Segment A1B3 crosses l2 at X.")


@figure("s16-pgm-intercepts", size=(3.2, 2.0), alt=ALT_PGM_INTERCEPTS)
def intercepts(c):
    d = P(1.0, 0.25)                         # the direction of the parallel lines
    A1, A2, A3 = P(0.3, 1.8), P(0.6, 0.95), P(0.9, 0.1)
    B1, B3 = A1 + 1.3 * d, A3 + 2.2 * d
    B2 = cross(B1, B3, A2, A2 + d)
    for k, Ak in enumerate((A1, A2, A3), 1):
        c.segment(Ak - 0.35 * d, Ak + 2.8 * d, color="muted")
        c.label(Ak + 2.8 * d, rf"\ell_{k}", pos="right", gap=2)
    ext(c, A1, A3, 0.25, 0.25)
    ext(c, B1, B3, 0.25, 0.25)
    c.label(A3 + 0.25 * (A3 - A1) / dist(A1, A3), "t", pos="below", gap=2)
    c.label(B3 + 0.25 * (B3 - B1) / dist(B1, B3), "s", pos="below", gap=2)
    X = cross(A1, B3, A2, A2 + d)
    c.segment(A1, B3, color="series3")
    for p in (A1, A2, A3, B1, B2, B3, X):
        c.point(p, r=1.5)
    c.equal_marks(A1, A2, 1)
    c.equal_marks(A2, A3, 1)
    c.equal_marks(B1, B2, 2)
    c.equal_marks(B2, B3, 2)
    for k, p in (("A_1", A1), ("A_2", A2), ("A_3", A3)):
        c.label(p, k, pos=152, gap=3)            # between the line t (up at 110 deg) and the line l_k (left at 194 deg)
    for k, p in (("B_1", B1), ("B_2", B2), ("B_3", B3)):
        c.label(p, k, pos=72, gap=3)             # between the line l_k (at 14 deg) and the line s (up at 136 deg)
    c.label(X, "X", pos="above", gap=3)
    check("B1B2 = B2B3", dist(B1, B2), dist(B2, B3))
    check("A1X = XB3", dist(A1, X), dist(X, B3))


ALT_PGM_DIVIDE = ("A horizontal segment AB. A ray from A rises to the right through P1, P2, P3, one tick on each "
                  "step. Segment P3B is solid; dashed segments from P2 and P1, in the same direction, meet AB at Q2 "
                  "and Q1.")


@figure("s16-pgm-divide", size=(3.0, 1.5), alt=ALT_PGM_DIVIDE)
def divide(c):
    A, B = P(0, 0), P(2.7, 0)
    u = P(0.62, 0.38)
    Ps = [A + k * u for k in (1, 2, 3)]
    c.segment(A, A + 3.35 * u, color="muted")
    c.segment(A, B, width=1.4)
    c.segment(Ps[2], B, color="series3")
    Qs = []
    for p in Ps[:2]:
        q = cross(A, B, p, p + (B - Ps[2]))
        Qs.append(q)
        c.segment(p, q, color="series3", dash="dashed")
    for p in Ps + Qs + [A, B]:
        c.point(p, r=1.5)
    for k, p in zip(("P_1", "P_2", "P_3"), Ps):
        c.label(p, k, pos="above left", gap=2.5)
    c.equal_marks(A, Ps[0], 1)
    c.equal_marks(Ps[0], Ps[1], 1)
    c.equal_marks(Ps[1], Ps[2], 1)
    c.label(A, "A", pos="below", gap=2.5)
    c.label(B, "B", pos="below", gap=2.5)
    c.label(Qs[0], "Q_1", pos="below", gap=2.5)
    c.label(Qs[1], "Q_2", pos="below", gap=2.5)
    check("AQ1 = AB/3", dist(A, Qs[0]), dist(A, B) / 3)
    check("Q1Q2 = AB/3", dist(Qs[0], Qs[1]), dist(A, B) / 3)


ALT_PGM_VARIGNON = ("A convex quadrilateral ABCD, A at the bottom left, the letters going anticlockwise. The "
                    "midpoints P, Q, R, S of AB, BC, CD, DA form a shaded quadrilateral PQRS. The dashed diagonal "
                    "AC crosses it.")


@figure("s16-pgm-varignon", size=(2.8, 1.8), alt=ALT_PGM_VARIGNON)
def varignon(c):
    A, B, C, D = P(0, 0), P(2.4, 0.2), P(2.0, 1.6), P(0.3, 1.2)
    M = [mid(A, B), mid(B, C), mid(C, D), mid(D, A)]
    c.polygon([A, B, C, D])
    c.polygon(M, fill=FILL, color="series1")
    c.segment(A, C, color="series3", dash="dashed")
    for p in M:
        c.point(p, r=1.6)
    names(c, {"A": A, "B": B, "C": C, "D": D})
    for k, p, pos in zip("PQRS", M, ("below", "right", "above", "left")):
        c.label(p, k, pos=pos, gap=3, color="series1")
    check("PQ = AC/2", dist(M[0], M[1]), dist(A, C) / 2)
    check("SR = AC/2", dist(M[3], M[2]), dist(A, C) / 2)


ALT_PGM_EXERCISES = ("(a) Triangle ABC: M on BC with one tick on BM and MC; the median AM with P halfway, two "
                     "ticks; the line BP meets AC at Q. (b) Square ABCD with E, F, G, H on its sides, one tick on "
                     "AE, BF, CG, DH; EFGH shaded. (c) A quadrilateral with dashed diagonals and the shaded PKRL.")


@figure("s16-pgm-exercises", size=(5.3, 1.6), panels=3, alt=ALT_PGM_EXERCISES)
def exercises(a, b, c):
    A, B, C = P(0.6, 1.5), P(0, 0), P(2.0, 0)
    M = mid(B, C)
    Pp = mid(A, M)
    Q = cross(B, Pp, A, C)
    a.polygon([A, B, C], fill=FILL)
    a.segment(A, M, color="series3")
    a.segment(B, Q, color="series3")
    a.equal_marks(B, M, 1)
    a.equal_marks(M, C, 1)
    a.equal_marks(A, Pp, 2)
    a.equal_marks(Pp, M, 2)
    names(a, {"A": A, "B": B, "C": C})
    a.label(M, "M", pos="below", gap=2.5)
    a.label(Pp, "P", pos="left", gap=3)
    a.label(Q, "Q", pos="right", gap=3)
    check("AQ = AC/3", dist(A, Q), dist(A, C) / 3)
    s, x = 1.4, 0.45
    A, B, C, D = P(0, 0), P(s, 0), P(s, s), P(0, s)
    E, F, G, H = P(x, 0), P(s, x), P(s - x, s), P(0, s - x)
    b.polygon([A, B, C, D])
    b.polygon([E, F, G, H], fill=FILL2, color="series2")
    for p, q in ((A, E), (B, F), (C, G), (D, H)):
        b.equal_marks(p, q, 1)
    names(b, {"A": A, "B": B, "C": C, "D": D})
    for k, p, pos in (("E", E, "below"), ("F", F, "right"), ("G", G, "above"), ("H", H, "left")):
        b.label(p, k, pos=pos, gap=2.5)
    A, B, C, D = P(0, 0), P(2.4, 0), P(1.6, 1.4), P(0.8, 1.6)
    Pm, R, K, L = mid(A, B), mid(C, D), mid(A, C), mid(B, D)
    c.polygon([A, B, C, D])
    c.segment(A, C, color="muted", dash="dashed")
    c.segment(B, D, color="muted", dash="dashed")
    c.polygon([Pm, K, R, L], fill=FILL, color="series1")
    for p in (Pm, R, K, L):
        c.point(p, r=1.5)
    names(c, {"A": A, "B": B, "C": C, "D": D})
    c.label(Pm, "P", pos="below", gap=2.5)
    c.label(R, "R", pos="above", gap=2.5)
    c.label(K, "K", pos="left", gap=3)
    c.label(L, "L", pos="right", gap=3)
