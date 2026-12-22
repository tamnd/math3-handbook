"""S16, Chapter 10: the steps of the theorem of Bolyai and Gerwien.

fig:ara-triangle-rectangle: (a) the triangle ABC cut along the midsegment MN and the perpendicular CP; (b) the half
    turns about M and N give the rectangle ABN'M'.
fig:ara-shear: (a) two parallelograms on the base AB whose top sides overlap, and the triangles ADF and BCE;
    (b) a chain of parallelograms on the same base, each one step of AB further along.
fig:ara-given-side: (a) a rectangle cut in half and laid out twice as long; (b) the rectangle ABCD and the
    parallelogram ABEF with AF = c; (c) the parallelogram and the rectangle on the base AF.

Method: points are numbers. The program checks the congruent pieces (three sides each), the right angles, the
lengths AF = c and h = 2 CP, and that the pieces on both sides have the same total area.
"""
import numpy as np

from mhb.figlib import FULL, figure, tint

TOL = 1e-9


def P(x, y):
    return np.array((x, y), float)


def mid(p, q):
    return (p + q) / 2


def dist(p, q):
    return float(np.linalg.norm(p - q))


def area(*pts):
    s = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


def sides(t):
    return sorted(dist(t[i], t[(i + 1) % 3]) for i in range(3))


def congruent(t1, t2):
    return all(abs(x - y) < TOL for x, y in zip(sides(t1), sides(t2)))


def right(v, p, q):
    return abs(float((p - v) @ (q - v))) < TOL


def names(c, pts):
    for p, n, pos in pts:
        c.point(p, n, pos=pos)


ALT_ARA_TRIANGLE_RECTANGLE = ("(a) The triangle ABC, cut by MN and by CP, perpendicular to MN at P, into three "
                              "shaded pieces. (b) The rectangle ABN'M', with M and N on its top side and right "
                              "angles marked at M' and N'. A dotted outline shows the old top.")


@figure("s16-ara-triangle-rectangle", size=(4.3, 1.6), panels=2, alt=ALT_ARA_TRIANGLE_RECTANGLE)
def triangle_rectangle(a, b):
    Aa, B, C = P(0, 0), P(5, 0), P(1.8, 3)
    assert dist(Aa, B) > max(dist(Aa, C), dist(B, C))
    M, N = mid(C, Aa), mid(C, B)
    Pp = P(C[0], M[1])
    M1, N1 = 2 * M - Pp, 2 * N - Pp
    assert M[0] < Pp[0] < N[0] and right(Pp, C, M)
    assert congruent((C, M, Pp), (Aa, M, M1)) and congruent((C, N, Pp), (B, N, N1))
    assert right(M1, Aa, N1) and right(N1, B, M1) and abs(dist(M1, N1) - dist(Aa, B)) < TOL
    assert abs(dist(Aa, M1) - C[1] / 2) < TOL
    assert abs(area(Aa, B, C) - area(Aa, B, N1, M1)) < TOL
    trap = [Aa, B, N, M]
    a.polygon(trap, fill=tint("series1", 0.85), width=0.6)
    a.polygon([C, M, Pp], fill=tint("series2", 0.75), width=0.6)
    a.polygon([C, Pp, N], fill=tint("series3", 0.75), width=0.6)
    a.polygon([Aa, B, C], width=1.1)
    a.right_angle(Pp, N, C, s=4)
    names(a, [(Aa, "A", "below left"), (B, "B", "below right"), (C, "C", "above"), (M, "M", "left"),
              (N, "N", "right"), (Pp, "P", "below")])
    a.caption = "three pieces"
    b.polygon(trap, fill=tint("series1", 0.85), width=0.6)
    b.polygon([Aa, M, M1], fill=tint("series2", 0.75), width=0.6)
    b.polygon([B, N1, N], fill=tint("series3", 0.75), width=0.6)
    b.polygon([Aa, B, N1, M1], width=1.1)
    b.polygon([Aa, B, C], color="muted", dash="dotted")
    b.right_angle(M1, Aa, N1, s=4)
    b.right_angle(N1, M1, B, s=4)
    names(b, [(Aa, "A", "below left"), (B, "B", "below right"), (M, "M", "above"), (N, "N", "above"),
              (M1, "M'", "above left"), (N1, "N'", "above right")])
    b.caption = "the same pieces"


ALT_ARA_SHEAR = ("(a) ABCD, solid, and ABEF, dashed, on AB, with D, F, C, E in that order along the top. (b) A "
                 "shaded rectangle on AB under a line m, a long thin ABCD with D and C far right on m, and dashed "
                 "parallelograms between them.")


@figure("s16-ara-shear", size=(FULL, 1.45), panels=2, ratios=(1.0, 1.35), alt=ALT_ARA_SHEAR)
def shear(a, b):
    Aa, B = P(0, 0), P(3, 0)
    D, F = P(0.8, 1.6), P(2.0, 1.6)
    C, E = D + (B - Aa), F + (B - Aa)
    assert congruent((Aa, D, F), (B, C, E))
    assert abs(area(Aa, B, C, D) - area(Aa, B, E, F)) < TOL
    a.polygon([Aa, B, C, F], fill=tint("series1", 0.85), width=0.6)
    a.polygon([Aa, D, F], fill=tint("series2", 0.7), width=0.6)
    a.polygon([B, C, E], fill=tint("series2", 0.7), width=0.6)
    a.polygon([Aa, B, C, D], color="series1", width=1.2)
    a.polygon([Aa, B, E, F], color="series3", width=1.2, dash="dashed")
    names(a, [(Aa, "A", "below left"), (B, "B", "below right"), (C, "C", "above"), (D, "D", "above left"),
              (E, "E", "above right"), (F, "F", "above")])
    a.caption = "the tops overlap"
    Aa, B = P(0, 0), P(1.5, 0)
    y, step = 1.2, 1.5
    starts = [4.8, 3.3, 1.8, 0.3]
    target = 0.0
    assert all(abs(starts[k] - starts[k + 1] - step) < TOL for k in range(3))
    assert starts[-1] <= target + step and starts[-2] > target + step
    b.path([P(-0.3, y), P(6.6, y)], color="muted")
    b.label(P(6.6, y), "m", pos="right")
    for k, x in enumerate(starts):
        col = "series1" if k == 0 else "muted"
        b.polygon([Aa, B, P(x + step, y), P(x, y)], color=col, width=1.2 if k == 0 else 0.7,
                  dash="solid" if k == 0 else "dashed")
    b.polygon([Aa, B, P(target + step, y), P(target, y)], fill=tint("series3", 0.8), color="series3", width=1.2)
    names(b, [(Aa, "A", "below left"), (B, "B", "below"), (P(starts[0], y), "D", "above"),
              (P(starts[0] + step, y), "C", "above")])
    b.caption = "a chain of steps"


ALT_ARA_GIVEN_SIDE = ("(a) Two shaded half-rectangles, stacked, then side by side. (b) The rectangle ABCD and the "
                      "dashed parallelogram ABEF, F on DC, E beyond C, AF marked c. (c) ABEF with AF marked c, and "
                      "a tilted rectangle on AF below it, with a right-angle mark at A.")


@figure("s16-ara-given-side", size=(FULL, 1.6), panels=3, ratios=(0.8, 1.15, 1.0), alt=ALT_ARA_GIVEN_SIDE)
def given_side(a, b, c):
    x, y = 1.2, 2.4
    a.polygon([P(0, 0), P(x, 0), P(x, y / 2), P(0, y / 2)], fill=tint("series1", 0.8), width=0.6)
    a.polygon([P(0, y / 2), P(x, y / 2), P(x, y), P(0, y)], fill=tint("series2", 0.8), width=0.6)
    a.polygon([P(x + 0.5, 0), P(2 * x + 0.5, 0), P(2 * x + 0.5, y / 2), P(x + 0.5, y / 2)],
              fill=tint("series1", 0.8), width=0.6)
    a.polygon([P(2 * x + 0.5, 0), P(3 * x + 0.5, 0), P(3 * x + 0.5, y / 2), P(2 * x + 0.5, y / 2)],
              fill=tint("series2", 0.8), width=0.6)
    a.caption = "halve and lay out"
    xx, yy, cc = 4.0, 1.5, 2.5
    Aa, B, C, D = P(0, 0), P(xx, 0), P(xx, yy), P(0, yy)
    F = P(np.sqrt(cc ** 2 - yy ** 2), yy)
    E = F + (B - Aa)
    assert abs(dist(Aa, F) - cc) < TOL and abs(area(Aa, B, E, F) - xx * yy) < TOL
    b.polygon([Aa, B, C, D], color="series1", width=1.2)
    b.polygon([Aa, B, E, F], fill=tint("series2", 0.82), color="series2", width=1.0, dash="dashed")
    b.label(mid(Aa, F), "c", pos="above left")
    names(b, [(Aa, "A", "below left"), (B, "B", "below right"), (C, "C", "above"), (D, "D", "above left"),
              (E, "E", "above right"), (F, "F", "above")])
    b.caption = "$ABCD$ and $ABEF$"
    u = (F - Aa) / cc
    n = P(u[1], -u[0])
    z = xx * yy / cc
    assert abs(float((B - Aa) @ n) - z) < TOL
    G, H = F + z * n, Aa + z * n
    assert abs(area(Aa, F, G, H) - xx * yy) < TOL and right(Aa, F, H)
    c.polygon([Aa, B, E, F], fill=tint("series2", 0.82), color="series2", width=1.0, dash="dashed")
    c.polygon([Aa, F, G, H], color="series3", width=1.2)
    c.right_angle(Aa, F, H, s=4)
    c.label(mid(Aa, F), "c", pos="above left")
    names(c, [(Aa, "A", "left"), (B, "B", "right"), (E, "E", "above right"), (F, "F", "above")])
    c.caption = "the side $c$"
