"""S16, Chapter 7: the figures of the three proofs of the theorem of Pythagoras.

fig:pyt-opening: a loop of rope with 12 equal pieces, pulled into the triangle with the sides 3, 4 and 5.
fig:pyt-similar: (a) the height CH of the right triangle ABC, with the pieces q = AH and p = BH; (b) the triangles
    ACH and CBH drawn apart, with the equal acute angles marked in the same colours.
fig:pyt-euclid: (a) the squares on the three sides and the congruent triangles GAB and CAE; (b) the square ACFG and
    the rectangle AHLE, and the square BCMN and the rectangle HBDL, in matching tints.
fig:pyt-garfield: (a) Garfield's trapezoid PQVU made of the triangles UPZ, ZQV and UZV; (b) four copies of the
    triangle in a square with the side a + b, and the inner square with the side c.

Method: points from coordinates with numpy, for the legs a = 3 and b = 4 (scaled); each function asserts the
lengths, the right angles and the areas that its caption states.
"""
import numpy as np

from mhb.figlib import figure, tint
from mhb.figlib.geom import A

TOL = 1e-9


def dist(p, q):
    return float(np.linalg.norm(A(p) - A(q)))


def cross(u, v):
    return float(u[0] * v[1] - u[1] * v[0])


def area(*pts):
    """The area of a polygon by the shoelace formula."""
    s = 0.0
    for i in range(len(pts)):
        s += cross(A(pts[i]), A(pts[(i + 1) % len(pts)]))
    return abs(s) / 2


def is_right(v, p, q):
    return abs(float((A(p) - A(v)) @ (A(q) - A(v)))) < TOL


def mark(c, v, p, q, color="ink", r=10.0):
    """The mark of the angle pqv at v, drawn on the inside whatever the orientation."""
    if cross(A(p) - A(v), A(q) - A(v)) > 0:
        c.angle(v, p, q, r=r, color=color)
    else:
        c.angle(v, q, p, r=r, color=color)


def angle(v, p, q):
    """The angle pvq in degrees."""
    u, w = A(p) - A(v), A(q) - A(v)
    return float(np.degrees(np.arccos(float(u @ w) / (np.linalg.norm(u) * np.linalg.norm(w)))))


def mid(p, q):
    return (A(p) + A(q)) / 2


ALT_PYT_OPENING = ("A right triangle with a right-angle mark at the bottom left. The left side is labelled 3, the "
                   "bottom side 4 and the sloping side 5. 12 dots are spaced evenly round it, one at each corner, "
                   "cutting the sides into 3, 4 and 5 equal pieces.")


@figure("s16-pyt-opening", size=(3.0, 1.9), alt=ALT_PYT_OPENING)
def opening(c):
    C, Aa, B = A((0, 0)), A((4, 0)), A((0, 3))
    assert abs(dist(C, Aa) ** 2 + dist(C, B) ** 2 - dist(Aa, B) ** 2) < TOL
    knots = [C + k * (Aa - C) / 4 for k in range(4)] + [Aa + k * (B - Aa) / 5 for k in range(5)]
    knots += [B + k * (C - B) / 3 for k in range(3)]
    assert len(knots) == 12
    for i in range(12):
        assert abs(dist(knots[i], knots[(i + 1) % 12]) - 1) < TOL
    c.polygon([C, Aa, B], color="series1", width=1.4)
    for k in knots:
        c.point(k, r=2.2)
    c.right_angle(C, Aa, B, s=7)
    c.label(mid(C, Aa), "4", pos="below")
    c.label(mid(C, B), "3", pos="left")
    c.label(mid(Aa, B), "5", pos="above right")


def right_triangle():
    """A = (0, 0), B = (5, 0) and C above with the legs BC = 3 and CA = 4; H is the foot of the height."""
    Pa, Pb = A((0, 0)), A((5, 0))
    q, p = 16 / 5, 9 / 5
    Pc, Ph = A((q, 12 / 5)), A((q, 0))
    assert abs(dist(Pb, Pc) - 3) < TOL and abs(dist(Pa, Pc) - 4) < TOL and is_right(Pc, Pa, Pb)
    assert is_right(Ph, Pc, Pa) and abs(dist(Pa, Ph) - q) < TOL and abs(dist(Ph, Pb) - p) < TOL
    assert abs(dist(Pc, Ph) ** 2 - p * q) < TOL
    return Pa, Pb, Pc, Ph


ALT_PYT_SIMILAR = ("(a) Right triangle ABC on the base AB, right angle at C; AC is b, BC a. A dashed height h from "
                   "C to H; braces mark q under AH and p under HB. Arcs: blue at A, orange at B. (b) Triangles ACH "
                   "and CBH apart, right angles at H; the arc at C is orange in ACH, blue in CBH.")


@figure("s16-pyt-similar", size=(5.0, 1.6), panels=2, ratios=(1.0, 1.16), alt=ALT_PYT_SIMILAR)
def similar(a, b):
    Pa, Pb, Pc, Ph = right_triangle()
    # the angle ACH equals the angle B, and the angle HCB equals the angle A
    assert abs(angle(Pc, Pa, Ph) - angle(Pb, Pa, Pc)) < 1e-9 and abs(angle(Pc, Ph, Pb) - angle(Pa, Pb, Pc)) < 1e-9
    a.polygon([Pa, Pb, Pc])
    a.segment(Pc, Ph, dash="dashed")
    a.right_angle(Pc, Pa, Pb)
    a.right_angle(Ph, Pb, Pc)
    mark(a, Pa, Pb, Pc, "series1")
    mark(a, Pb, Pa, Pc, "series2")
    a.point(Pa, "A", pos="below left")
    a.point(Pb, "B", pos="below right")
    a.point(Pc, "C", pos="above")
    a.point(Ph, "H", pos="below")
    a.label(mid(Pa, Pc), "b", pos="above left")
    a.label(mid(Pb, Pc), "a", pos="above right")
    a.label(mid(Pc, Ph), "h", pos="right")
    a.brace(Ph, Pa, "q")
    a.brace(Pb, Ph, "p")
    # (b): ACH and CBH moved apart, in the same position as in (a)
    s2 = A((0.8, 0))
    L = [Pa, Ph, Pc]
    b.polygon(L, fill=tint("series1", 0.85))
    b.right_angle(L[1], L[0], L[2])
    mark(b, L[0], L[1], L[2], "series1")
    mark(b, L[2], L[0], L[1], "series2")
    for p, n, pos in zip(L, "AHC", ("below left", "below", "above")):
        b.point(p, n, pos=pos)
    b.label(mid(L[0], L[2]), "b", pos="above left")
    R = [Ph + s2, Pb + s2, Pc + s2]
    b.polygon(R, fill=tint("series2", 0.85))
    b.right_angle(R[0], R[1], R[2])
    mark(b, R[1], R[0], R[2], "series2")
    mark(b, R[2], R[0], R[1], "series1")
    for p, n, pos in zip(R, "HBC", ("below", "below right", "above")):
        b.point(p, n, pos=pos)
    b.label(mid(R[1], R[2]), "a", pos="above right")


def euclid_points():
    Pa, Pb, Pc, Ph = right_triangle()
    a_, b_, c_ = 3.0, 4.0, 5.0
    E, D = A((0, -c_)), A((c_, -c_))
    L = A((Ph[0], -c_))
    u = Pc - Pa
    G = Pa + A((-u[1], u[0]))
    F = Pc + (G - Pa)
    v = Pc - Pb
    N = Pb + A((v[1], -v[0]))
    M = Pc + (N - Pb)
    # the squares lie on the side away from the triangle
    assert cross(Pc - Pa, G - Pa) * cross(Pc - Pa, Pb - Pa) < 0
    assert cross(Pc - Pb, N - Pb) * cross(Pc - Pb, Pa - Pb) < 0
    # Step 1: B, C, F collinear and A, C, M collinear
    assert abs(cross(Pc - Pb, F - Pb)) < TOL and abs(cross(Pc - Pa, M - Pa)) < TOL
    # Step 2: GAB and CAE congruent (three sides)
    for x, y in ((dist(G, Pa), dist(Pc, Pa)), (dist(Pa, Pb), dist(Pa, E)), (dist(G, Pb), dist(Pc, E))):
        assert abs(x - y) < TOL
    # Steps 3 and 4: halves, and the areas of the rectangles
    assert abs(area(G, Pa, Pb) - b_ ** 2 / 2) < TOL and abs(area(Pc, Pa, E) - area(Pa, Ph, L, E) / 2) < TOL
    assert abs(area(Pa, Ph, L, E) - b_ ** 2) < TOL and abs(area(Ph, Pb, D, L) - a_ ** 2) < TOL
    return dict(A=Pa, B=Pb, C=Pc, H=Ph, D=D, E=E, L=L, F=F, G=G, M=M, N=N)


def euclid_frame(c, P):
    c.polygon([P["A"], P["B"], P["D"], P["E"]])
    c.polygon([P["A"], P["C"], P["F"], P["G"]])
    c.polygon([P["B"], P["N"], P["M"], P["C"]])
    c.polygon([P["A"], P["B"], P["C"]], width=1.2)
    c.segment(P["C"], P["L"], dash="dashed")
    pos = dict(A="left", B="right", C="above", D="below right", E="below left", F="above", G="left",
               M="above", N="right", H="below left", L="below")
    for k, p in pos.items():
        c.point(P[k], k, pos=p)


ALT_PYT_EUCLID = ("(a) Right triangle ABC, hypotenuse AB horizontal, C above. Squares ABDE below, ACFG at the upper "
                  "left, BCMN at the upper right. A dashed line from C through H on AB to L on ED. Triangles GAB "
                  "and CAE shaded. (b) Square ACFG and rectangle AHLE in one colour, square BCMN and rectangle HBDL "
                  "in another.")


@figure("s16-pyt-euclid", size=(5.0, 2.9), panels=2, alt=ALT_PYT_EUCLID)
def euclid(a, b):
    P = euclid_points()
    a.polygon([P["G"], P["A"], P["B"]], fill=tint("series1", 0.75), color="series1")
    a.polygon([P["C"], P["A"], P["E"]], fill=tint("series2", 0.75), color="series2")
    euclid_frame(a, P)
    b.polygon([P["A"], P["C"], P["F"], P["G"]], fill=tint("series1", 0.75))
    b.polygon([P["A"], P["H"], P["L"], P["E"]], fill=tint("series1", 0.75))
    b.polygon([P["B"], P["N"], P["M"], P["C"]], fill=tint("series2", 0.75))
    b.polygon([P["H"], P["B"], P["D"], P["L"]], fill=tint("series2", 0.75))
    euclid_frame(b, P)


ALT_PYT_GARFIELD = ("(a) Trapezoid PQVU, P and Q at the bottom, right angles at P and Q, Z on PQ. PU is a, PZ b, ZQ "
                    "a, QV b; UZ and ZV are c, with a right angle at Z. (b) A square with sides split into a and b; "
                    "four right triangles at its corners around a tilted square of side c, with a dashed diagonal.")


@figure("s16-pyt-garfield", size=(4.6, 2.0), panels=2, alt=ALT_PYT_GARFIELD)
def garfield(a, b):
    la, lb = 1.5, 2.0
    lc = float(np.hypot(la, lb))
    P, Z, Q = A((0, 0)), A((lb, 0)), A((la + lb, 0))
    U, V = A((0, la)), A((la + lb, lb))
    assert abs(dist(U, Z) - lc) < TOL and abs(dist(Z, V) - lc) < TOL and is_right(Z, U, V)
    assert abs(area(P, Q, V, U) - (la + lb) ** 2 / 2) < TOL
    assert abs(area(U, P, Z) + area(Z, Q, V) + area(U, Z, V) - area(P, Q, V, U)) < TOL
    a.polygon([U, P, Z], fill=tint("series1", 0.8))
    a.polygon([Z, Q, V], fill=tint("series1", 0.8))
    a.polygon([U, Z, V], fill=tint("series2", 0.8))
    a.right_angle(P, Q, U)
    a.right_angle(Q, V, P)
    a.right_angle(Z, V, U)
    for p, n, pos in ((P, "P", "below left"), (Z, "Z", "below"), (Q, "Q", "below right"), (U, "U", "above left"),
                      (V, "V", "above right")):
        a.point(p, n, pos=pos)
    a.label(mid(P, U), "a", pos="left")
    a.label(mid(P, Z), "b", pos="below")
    a.label(mid(Z, Q), "a", pos="below")
    a.label(mid(Q, V), "b", pos="right")
    a.label(mid(U, Z), "c", pos="above right")
    a.label(mid(Z, V), "c", pos="above left")
    s = la + lb
    Z1, Z2, Z3, Z4 = A((lb, 0)), A((s, lb)), A((la, s)), A((0, la))
    corners = [A((0, 0)), A((s, 0)), A((s, s)), A((0, s))]
    inner = [Z1, Z2, Z3, Z4]
    for i in range(4):
        assert abs(dist(inner[i], inner[(i + 1) % 4]) - lc) < TOL
        assert is_right(inner[i], inner[i - 1], inner[(i + 1) % 4])
    assert abs(s ** 2 - 4 * la * lb / 2 - lc ** 2) < TOL
    tri = [(corners[0], Z1, Z4), (corners[1], Z2, Z1), (corners[2], Z3, Z2), (corners[3], Z4, Z3)]
    for t in tri:
        b.polygon(list(t), fill=tint("series1", 0.8))
    b.polygon(inner, fill=tint("series2", 0.8))
    b.segment(Z4, Z2, dash="dashed")
    for p, q, t, pos in ((corners[0], Z1, "b", "below"), (Z1, corners[1], "a", "below"),
                         (corners[1], Z2, "b", "right"), (Z2, corners[2], "a", "right"),
                         (corners[2], Z3, "b", "above"), (Z3, corners[3], "a", "above"),
                         (corners[3], Z4, "b", "left"), (Z4, corners[0], "a", "left")):
        b.label(mid(p, q), t, pos=pos)
    b.label(mid(Z1, Z2), "c", pos="above left")
