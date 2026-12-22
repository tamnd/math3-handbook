"""S16, Chapter 12: the figures of the chapter on proofs with coordinates.

fig:cop-opening: the triangle A(0, 6), B(-2, 0), C(3, 0) on a grid, with its circumcentre O, centroid G and
    orthocentre H on one line.
fig:cop-axes: the coordinates of a point P: the feet X and Y of the perpendiculars from P to the two axes.
fig:cop-section: the point P of the segment AB with AP : PB = 1 : 2, and the x-coordinates of A, P and B.
fig:cop-slopes: (a) two parallel lines with the same slope triangles; (b) two perpendicular lines through P with the
    points Q = P + (1, m1) and R = P + (1, m2).
fig:cop-placing: (a) a parallelogram with A at the origin and AB on the x-axis; (b) a triangle with B at the origin,
    BC on the x-axis and the midpoints M, N of AB, AC.
fig:cop-varignon: the midpoints P, Q, R, S of the sides of (a) a dart and (b) a crossed quadrilateral form a
    parallelogram.
fig:cop-centres: the triangle A(0, a), B(b, 0), C(c, 0) with O, G and H for (a) an acute triangle, a = 4, b = -2,
    c = 5, and (b) a triangle with an obtuse angle at B, a = 3, b = 1, c = 5.
fig:cop-circle: (a) the tangent px + qy = r^2 at P to the circle x^2 + y^2 = r^2, and a point Q of it;
    (b) the angle APB in a semicircle.

Method: the points are computed with numpy; check() tests the facts that the captions and the text state.
"""
import math

import numpy as np

from mhb.figlib import FILL, figure, tint
from mhb.figlib.geom import A

TOL = 1e-9


def check(ok: bool, what: str):
    if not ok:
        raise AssertionError(what)


def dist(p, q) -> float:
    return float(np.linalg.norm(A(q) - A(p)))


def mid(p, q):
    return (A(p) + A(q)) / 2


def centres(a, b, c):
    """Circumcentre, centroid and orthocentre of A(0, a), B(b, 0), C(c, 0), by the formulas of the chapter."""
    O = A(((b + c) / 2, (a * a + b * c) / (2 * a)))
    G = A(((b + c) / 3, a / 3))
    H = A((0, -b * c / a))
    Aa, B, C = A((0, a)), A((b, 0)), A((c, 0))
    check(abs(dist(O, Aa) - dist(O, B)) < TOL and abs(dist(O, B) - dist(O, C)) < TOL, "O is equidistant")
    check(np.allclose(G, (Aa + B + C) / 3), "G is the average")
    for v, p, q in ((Aa, B, C), (B, C, Aa), (C, Aa, B)):
        check(abs(float((H - v) @ (q - p))) < TOL, "H is on each altitude")
    check(np.allclose(G, (H + 2 * O) / 3), "G = (H + 2 O) / 3")
    return Aa, B, C, O, G, H


ALT_COP_OPENING = ("Grid: x-axis minus 3 to 3, y-axis minus 1 to 6. Shaded triangle with A at 6 on the y-axis, B at "
                   "minus 2 and C at 3 on the x-axis. H at 1 on the y-axis, G and O on a dashed line rising right.")


@figure("s16-cop-opening", size=(2.8, 2.6), alt=ALT_COP_OPENING)
def opening(c):
    Aa, B, C, O, G, H = centres(6, -2, 3)
    check(np.allclose(O, (0.5, 2.5)) and np.allclose(H, (0, 1)) and np.allclose(G, (1 / 3, 2)), "numbers")
    c.axes(-3, 4, -1, 7, xticks=range(-3, 4), yticks=range(-1, 7), grid=True, halo=True)   # AB runs through 5
    c.polygon([Aa, B, C], fill=tint("series1", 0.85), layer=FILL)   # under the axes and the grid
    d = (O - H) / dist(O, H)
    c.segment(H - 1.6 * d, O + 2.2 * d, color="series2", dash="dashed")
    c.point(Aa, "A", pos="right")
    c.point(B, "B", pos="above left")
    c.point(C, "C", pos="above right")
    c.point(O, "O", pos="right", color="series2")
    c.point(G, "G", pos="below right", color="series2")
    c.point(H, "H", pos="below right", color="series2")


ALT_COP_AXES = ("Axes meeting at O, and P up and to the right. Dashed segments from P meet the x-axis at X and the "
                "y-axis at Y with right-angle marks. OX is marked x and OY is marked y.")


@figure("s16-cop-axes", size=(2.6, 1.9), alt=ALT_COP_AXES)
def axes(c):
    P = A((3, 2))
    X, Y, O = A((3, 0)), A((0, 2)), A((0, 0))
    check(abs(float((P - X) @ (X - O))) < TOL and abs(float((P - Y) @ (Y - O))) < TOL, "feet")
    c.axes(-0.5, 4, -0.5, 3, xticks=(), yticks=(), zero="", halo=True)
    c.segment(P, X, dash="dashed")
    c.segment(P, Y, dash="dashed")
    c.right_angle(X, P, A((4, 0)))
    c.right_angle(Y, P, A((0, 3)))
    c.point(O, "O", pos="below left")
    c.point(P, "P", pos="above right", color="series1")
    c.point(X, "X", pos="below")
    c.point(Y, "Y", pos="left")
    c.label(mid(O, X), "x", pos="below")
    c.label(mid(O, Y), "y", pos="left")


ALT_COP_SECTION = ("Axes x and y. A segment rises from A(x1, y1) to B(x2, y2) through P(x, y), AP marked m and PB "
                   "marked n. Dashed verticals drop from A, P and B to x1, x and x2 on the x-axis.")


@figure("s16-cop-section", size=(3.2, 2.0), alt=ALT_COP_SECTION)
def section(c):
    Aa, B = A((1, 1)), A((7, 4))
    t = 1 / 3
    P = Aa + t * (B - Aa)
    check(abs(dist(Aa, P) / dist(P, B) - 0.5) < TOL, "AP : PB = 1 : 2")
    check(abs(P[0] - (2 * Aa[0] + 1 * B[0]) / 3) < TOL, "section formula")
    c.axes(-0.3, 8, -0.3, 5, xticks=(), yticks=(), zero="", halo=True)
    c.segment(Aa, B, color="series1", width=1.2)
    for p, name in ((Aa, "x_1"), (P, "x"), (B, "x_2")):
        c.segment(p, (p[0], 0), dash="dashed", color="muted")
        c.tick((p[0], 0), (0, 1))
        c.label((p[0], 0), name, pos="below", gap=3)
    c.point(Aa, "A(x_1, y_1)", pos="below right")    # left of A it would cross the y axis
    c.point(B, "B(x_2, y_2)", pos="above left")
    c.point(P, "P(x, y)", pos="above left", color="series2")
    c.label(mid(Aa, P), "m", pos="below right")
    c.label(mid(P, B), "n", pos="below right")


ALT_COP_SLOPES = ("(a) Two parallel rising lines, each with a dashed slope triangle marked 2 across, 1 up. (b) "
                  "Rising and falling lines perpendicular at P. Shaded PQR, Q above R, QR marked m1 minus m2; a "
                  "dashed horizontal joins P to QR.")


@figure("s16-cop-slopes", size=(4.6, 2.0), panels=2, alt=ALT_COP_SLOPES)
def slopes(a, b):
    # (a) two parallel lines with the slope 1/2
    m = 0.5
    a.axes(-0.3, 5, -0.3, 4, xticks=(), yticks=(), zero="", halo=True)
    for k in (2.0, 0.5):
        f = lambda x: m * x + k
        a.segment((0, f(0)), (4.6, f(4.6)), color="series1")
        p, q = A((1, f(1))), A((3, f(3)))
        r = A((3, f(1)))
        a.segment(p, r, dash="dashed")
        a.segment(r, q, dash="dashed")
        a.label(mid(p, r), "2", pos="below", size="footnotesize")
        a.label(mid(r, q), "1", pos="right", size="footnotesize")
    # (b) perpendicular lines through P with slopes 2 and -1/2
    m1, m2 = 2.0, -0.5
    check(abs(m1 * m2 + 1) < TOL, "perpendicular slopes")
    P = A((1, 1.5))
    Q, R = P + A((1, m1)), P + A((1, m2))
    check(abs(dist(P, Q) ** 2 + dist(P, R) ** 2 - dist(Q, R) ** 2) < TOL, "Pythagoras in PQR")
    b.axes(-0.3, 3, -0.3, 4, xticks=(), yticks=(), zero="", halo=True)
    b.segment(P - 0.55 * (Q - P), P + 1.25 * (Q - P), color="series1")
    b.segment(P - 0.9 * (R - P), P + 1.8 * (R - P), color="series2")
    b.polygon([P, Q, R], fill=tint("series1", 0.85), color="ink")
    b.right_angle(P, R, Q)
    b.segment(P, (P[0] + 1, P[1]), dash="dashed", color="muted")
    # P and R are on the line of slope -1/2, so their names go below it.
    b.point(P, "P", pos=205)
    b.point(Q, "Q", pos="right")
    b.point(R, "R", pos="below")
    b.label(mid(Q, R), "m_1 - m_2", pos="right", size="footnotesize")


ALT_COP_PLACING = ("(a) The shaded parallelogram A(0, 0), B(a, 0), C(a + b, c), D(b, c); dashed diagonals cross at "
                   "a marked point. (b) The shaded triangle B(0, 0), C(2c, 0), A(2a, 2b); MN joins M(a, b) on AB "
                   "and N(a + c, b) on AC.")


@figure("s16-cop-placing", size=(4.8, 1.9), panels=2, alt=ALT_COP_PLACING)
def placing(a, b):
    pa, pb, pc = 3.0, 1.0, 2.0
    Aa, B, D = A((0, 0)), A((pa, 0)), A((pb, pc))
    C = A((pa + pb, pc))
    check(np.allclose(mid(Aa, C), mid(B, D)), "diagonals bisect each other")
    a.axes(-0.4, 4.6, -0.4, 2.8, xticks=(), yticks=(), zero="", halo=True)
    a.polygon([Aa, B, C, D], fill=tint("series1", 0.85))
    a.segment(Aa, C, dash="dashed")
    a.segment(B, D, dash="dashed")
    a.point(Aa, "A(0, 0)", pos="below left")
    a.point(B, "B(a, 0)", pos="below")
    a.point(C, "C(a + b, c)", pos="above right")
    a.point(D, "D(b, c)", pos="above")
    a.point(mid(Aa, C), color="series2")
    # (b) B at the origin, C = (2c, 0), A = (2a, 2b)
    qa, qb, qc = 1.7, 1.2, 2.3
    B, C, Aa = A((0, 0)), A((2 * qc, 0)), A((2 * qa, 2 * qb))
    M, N = mid(Aa, B), mid(Aa, C)
    check(abs(M[1] - N[1]) < TOL and abs(dist(M, N) - dist(B, C) / 2) < TOL, "midpoint theorem")
    b.axes(-0.4, 6.2, -0.4, 2.8, xticks=(), yticks=(), zero="", halo=True)
    b.polygon([Aa, B, C], fill=tint("series1", 0.85))
    b.segment(M, N, color="series2", width=1.2)
    b.point(Aa, "A(2a, 2b)", pos="above")
    b.point(B, "B(0, 0)", pos="below left")
    b.point(C, "C(2c, 0)", pos="below")
    b.point(M, "M(a, b)", pos="left")
    b.point(N, "N(a + c, b)", pos="right")


def varignon_panel(c, pts, xr, yr):
    Aa, B, C, D = (A(p) for p in pts)
    P, Q, R, S = mid(Aa, B), mid(B, C), mid(C, D), mid(D, Aa)
    check(np.allclose(Q - P, R - S) and np.allclose(Q - P, (C - Aa) / 2), "same steps")
    c.polygon([Aa, B, C, D])
    c.segment(Aa, C, dash="dashed", color="muted")
    c.segment(B, D, dash="dashed", color="muted")
    c.polygon([P, Q, R, S], fill=tint("series1", 0.8), color="series1")
    return Aa, B, C, D, P, Q, R, S


ALT_COP_VARIGNON = ("(a) The dart ABCD, C inside near the middle. (b) The crossed ABCD, D and B on top, A and C "
                    "below, AB crossing CD. Each has the shaded PQRS through the midpoints P of AB, Q of BC, R of "
                    "CD and S of DA.")


@figure("s16-cop-varignon", size=(4.6, 2.0), panels=2, alt=ALT_COP_VARIGNON)
def varignon(a, b):
    Aa, B, C, D, P, Q, R, S = varignon_panel(a, [(0.3, 0.3), (5, 1), (2.2, 2), (1, 4.6)], (-0.3, 5.3), (-0.3, 5))
    # the dart: the angle at C is a reflex angle
    cr = lambda u, v: float(u[0] * v[1] - u[1] * v[0])
    check(cr(C - B, D - C) < 0 < cr(B - Aa, C - B), "a dart")
    for p, n, pos in ((Aa, "A", "below left"), (B, "B", "right"), (C, "C", 280), (D, "D", "above")):
        a.point(p, n, pos=pos)
    for p, n, pos in ((P, "P", "below"), (Q, "Q", "below"), (R, "R", "right"), (S, "S", "left")):
        a.point(p, n, pos=pos, color="series1")
    Aa, B, C, D, P, Q, R, S = varignon_panel(b, [(0.3, 0.3), (5, 4), (6, 0.3), (1, 3)], (-0.3, 6.5), (-0.3, 4.5))
    for p, n, pos in ((Aa, "A", "below left"), (B, "B", "above"), (C, "C", "below right"), (D, "D", "above left")):
        b.point(p, n, pos=pos)
    for p, n, pos in ((P, "P", "above"), (Q, "Q", "right"), (R, "R", "below"), (S, "S", "left")):
        b.point(p, n, pos=pos, color="series1")


def centres_panel(c, a, b, cc, xr, yr, full=True):
    Aa, B, C, O, G, H = centres(a, b, cc)
    c.axes(xr[0], xr[1], yr[0], yr[1], xticks=(), yticks=(), zero="", halo=True)
    c.polygon([Aa, B, C], fill=tint("series1", 0.85), layer=FILL)   # under the axes
    d = (O - H) / dist(O, H)
    c.segment(H - 0.9 * d, O + 1.2 * d, color="series2", dash="dashed")
    c.point(Aa, "A(0, a)" if full else "A", pos="right" if full else "above right")
    c.point(B, "B(b, 0)" if full else "B", pos="below" if full else 155)
    c.point(C, "C(c, 0)" if full else "C", pos="below")
    c.point(O, "O", pos="right", color="series2")
    # In (a) the line HO falls to the right and H is close to AB; in (b) it rises to the right through G.
    c.point(G, "G", pos="above right" if full else "below right", color="series2")
    c.point(H, "H", pos="above right" if full else "left", color="series2")
    return Aa, B, C


ALT_COP_CENTRES = ("Two shaded triangles on axes, each with a dashed line through H, G, O. (a) A(0, a), B(b, 0), "
                   "C(c, 0); H, G, O inside. (b) A on the y-axis, B just right of the origin, C further; H on the "
                   "y-axis below, G inside, O above.")


@figure("s16-cop-centres", size=(4.8, 2.3), panels=2, alt=ALT_COP_CENTRES)
def centres_fig(a, b):
    Aa, B, C = centres_panel(a, 4, -2, 5, (-2.8, 6.4), (-0.5, 4.6))
    for v, p, q in ((Aa, B, C), (B, C, Aa), (C, Aa, B)):
        check(float((p - v) @ (q - v)) > 0, "acute")
    Aa, B, C = centres_panel(b, 3, 1, 5, (-0.8, 5.6), (-2.2, 3.6), full=False)
    check(float((Aa - B) @ (C - B)) < 0, "obtuse at B")
    b.segment(B, (0, 0), dash="dashed", color="muted")


ALT_COP_CIRCLE = ("(a) Circle about O; radius OP to P(p, q); tangent at P with a right-angle mark; dashed OQ to Q "
                  "on the tangent. (b) Circle about O, A(minus r, 0), B(r, 0); P(x, y) above joined to A and B, "
                  "right-angle mark at P.")


@figure("s16-cop-circle", size=(4.6, 2.1), panels=2, alt=ALT_COP_CIRCLE)
def circle(a, b):
    r = 2.0
    O = A((0, 0))
    P = A((1.2, 1.6))
    check(abs(dist(O, P) - r) < TOL, "P on the circle")
    u = A((-P[1], P[0])) / r
    Q = P + 1.3 * u
    check(abs(P[0] * Q[0] + P[1] * Q[1] - r * r) < TOL, "Q on the tangent")
    check(abs(dist(O, Q) ** 2 - (r * r + dist(P, Q) ** 2)) < TOL, "OQ^2 = r^2 + PQ^2")
    a.circle(O, r, color="series1")
    a.segment(P - 1.2 * u, P + 1.8 * u)
    a.segment(O, P)
    a.segment(O, Q, dash="dashed")
    a.right_angle(P, O, Q)
    a.point(O, "O", pos="below left")
    a.point(P, "P(p, q)", pos="above right")
    a.point(Q, "Q", pos="above")
    # (b) the angle in a semicircle
    Aa, B = A((-r, 0)), A((r, 0))
    x = -0.8
    P = A((x, math.sqrt(r * r - x * x)))
    m1, m2 = P[1] / (P[0] + r), P[1] / (P[0] - r)
    check(abs(m1 * m2 + 1) < TOL, "slopes multiply to -1")
    b.circle(O, r, color="series1")
    b.segment(Aa, B)
    b.polygon([Aa, P, B])
    b.right_angle(P, B, Aa)
    b.point(O, "O", pos="below")
    b.point(Aa, "A(-r, 0)", pos="left")
    b.point(B, "B(r, 0)", pos="right")
    b.point(P, "P(x, y)", pos="above left")
