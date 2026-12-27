"""S16, Chapter 10: the axioms of area and the first formulas.

fig:ara-opening: (a) an L made of three unit squares; (b) a square with the side sqrt(3).
fig:ara-regions: one hexagonal region with a dent, cut into five triangles and into four triangles.
fig:ara-rectangle: (a) a 3 by 2 rectangle of unit squares; (b) the unit square cut into nine squares, with a
    rectangle of two of them shaded.
fig:ara-parallelogram: the parallelogram ABCD, the rectangle D'C'CD and the trapezoid AC'CD, (a) leaning a little,
    (b) leaning far, with D' beyond B.
fig:ara-triangle: (a) the triangle ABC as half the parallelogram ABDC; (b) an obtuse triangle and its height.
fig:ara-trapezoid: a trapezoid cut by the diagonal AC, with the height h.
fig:ara-same-base: (a) three triangles on the base AB with their tops on a parallel m; (b) the quadrilateral ABCD
    and the triangle AED of the same area.

Method: the points are numbers; feet, midpoints and crossings are computed, and each function asserts the right
angles, the congruences and the equal areas that its caption states, with the shoelace formula for areas.
"""
import numpy as np

from mhb.figlib import figure, tint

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


def foot(p, a, b):
    d = (b - a) / np.linalg.norm(b - a)
    return a + float((p - a) @ d) * d


def meet(p1, p2, q1, q2):
    d1, d2 = p2 - p1, q2 - q1
    t = np.linalg.solve(np.array([d1, -d2]).T, q1 - p1)[0]
    return p1 + t * d1


def sides(t):
    return sorted(dist(t[i], t[(i + 1) % 3]) for i in range(3))


def congruent(t1, t2):
    return all(abs(x - y) < TOL for x, y in zip(sides(t1), sides(t2)))


def names(c, pts):
    for p, n, pos in pts:
        c.point(p, n, pos=pos)


ALT_ARA_OPENING = ("(a) An L of three shaded unit squares, two side by side and one on top of the left one, with "
                   "dashed lines between them; one bottom edge is marked 1. (b) A larger shaded square with a "
                   "question mark inside, its side marked square root of 3.")


@figure("s16-ara-opening", size=(3.2, 1.5), panels=2, alt=ALT_ARA_OPENING)
def opening(a, b):
    L = [P(0, 0), P(2, 0), P(2, 1), P(1, 1), P(1, 2), P(0, 2)]
    assert abs(area(*L) - 3) < TOL
    a.polygon(L, fill=tint("series1", 0.8))
    a.segment(P(1, 0), P(1, 1), dash="dashed")
    a.segment(P(0, 1), P(1, 1), dash="dashed")
    a.label(P(0.5, 0), "1", pos="below")
    a.caption = "area $3$"
    s = np.sqrt(3)
    S = [P(0, 0), P(s, 0), P(s, s), P(0, s)]
    assert abs(area(*S) - 3) < TOL
    b.polygon(S, fill=tint("series2", 0.8))
    b.label(P(s / 2, 0), r"\sqrt{3}", pos="below")
    b.label(P(s / 2, s / 2), "?", math=False)
    b.caption = r"side $\sqrt{3}$"


HEX = [P(0, 0), P(4, 0), P(4, 2.2), P(2.2, 1.2), P(1.2, 2.6), P(0, 2)]


ALT_ARA_REGIONS = ("A six-sided region dented at the top, drawn twice. (a) Cuts from the bottom left corner to the "
                   "peak and the dent, and from the dent to the bottom right corner and a base point. (b) Cuts from "
                   "the dent to the top left, bottom left and bottom right corners.")


@figure("s16-ara-regions", size=(3.7, 1.4), panels=2, alt=ALT_ARA_REGIONS)
def regions(a, b):
    V = HEX
    M = P(2, 0)
    cut5 = [(V[0], M, V[3]), (M, V[1], V[3]), (V[1], V[2], V[3]), (V[0], V[3], V[4]), (V[0], V[4], V[5])]
    cut4 = [(V[3], V[4], V[5]), (V[3], V[5], V[0]), (V[3], V[0], V[1]), (V[3], V[1], V[2])]
    for cut in (cut5, cut4):
        assert abs(sum(area(*t) for t in cut) - area(*V)) < TOL
    for c, cut in ((a, cut5), (b, cut4)):
        for i, t in enumerate(cut):
            c.polygon(list(t), fill=tint(f"series{i % 3 + 1}", 0.82), width=0.6)
        c.polygon(V, width=1.1)
    a.caption = "five triangles"
    b.caption = "four triangles"


ALT_ARA_RECTANGLE = ("(a) A rectangle marked 3 and 2, ruled into unit squares. (b) A square marked 1 on two sides, "
                     "ruled into 9 small squares, with 2 at the bottom left shaded. Label: 2/3 times 1/3 equals "
                     "2/9.")


@figure("s16-ara-rectangle", size=(3.3, 1.5), panels=2, alt=ALT_ARA_RECTANGLE)
def rectangle(a, b):
    a.polygon([P(0, 0), P(3, 0), P(3, 2), P(0, 2)], fill=tint("series1", 0.82))
    for x in (1, 2):
        a.segment(P(x, 0), P(x, 2), width=0.6)
    a.segment(P(0, 1), P(3, 1), width=0.6)
    a.label(P(1.5, 0), "3", pos="below")
    a.label(P(0, 1), "2", pos="left")
    s = 2.0
    b.polygon([P(0, 0), P(2 * s / 3, 0), P(2 * s / 3, s / 3), P(0, s / 3)], fill=tint("series2", 0.7))
    b.polygon([P(0, 0), P(s, 0), P(s, s), P(0, s)])
    for k in (1, 2):
        b.segment(P(k * s / 3, 0), P(k * s / 3, s), width=0.6)
        b.segment(P(0, k * s / 3), P(s, k * s / 3), width=0.6)
    assert abs(area(P(0, 0), P(2 / 3, 0), P(2 / 3, 1 / 3), P(0, 1 / 3)) - 2 / 9) < TOL
    b.label(P(s / 2, 0), "1", pos="below")
    b.label(P(0, s / 2), "1", pos="left")
    a.caption = "6 unit squares"
    b.caption = r"$\tfrac23 \cdot \tfrac13 = \tfrac29$"


def parallelogram_panel(c, Aa, B, D, overlap=False):
    C = B + (D - Aa)
    D1, C1 = foot(D, Aa, B), foot(C, Aa, B)
    h = dist(D, D1)
    assert abs(dist(C, C1) - h) < TOL and abs(dist(D1, C1) - dist(Aa, B)) < TOL
    assert congruent((Aa, D1, D), (B, C1, C))
    # the two ways of filling the trapezoid AC'CD
    assert abs(area(Aa, B, C, D) + area(B, C1, C) - area(Aa, C1, C, D)) < TOL
    assert abs(area(Aa, D1, D) + area(D1, C1, C, D) - area(Aa, C1, C, D)) < TOL
    assert abs(area(Aa, B, C, D) - dist(Aa, B) * h) < TOL
    c.polygon([B, C1, C], fill=tint("series2", 0.75), width=0.6)
    if overlap:
        c.polygon([Aa, D1, D], color="series3", width=1.3, dash="dashed")
    else:
        c.polygon([Aa, D1, D], fill=tint("series3", 0.75), width=0.6)
    c.polygon([Aa, B, C, D], color="series1", width=1.2)
    c.segment(D1, D, dash="dashed")
    c.segment(B, C1, dash="dashed")
    c.segment(C1, C, dash="dashed")
    c.right_angle(D1, C1, D, s=5)
    c.right_angle(C1, C, Aa, s=5)
    c.label(mid(D1, D), "h", pos="left" if overlap else "right")
    names(c, [(Aa, "A", "below left"), (B, "B", "below"), (C, "C", "above right"), (D, "D", "above left"),
              (D1, "D'", "below"), (C1, "C'", "below right")])


ALT_ARA_PARALLELOGRAM = ("Two parallelograms ABCD on base AB. Dashed heights with right-angle marks: DD', marked h, "
                         "and CC' to AB extended. (a) D' between A and B; AD'D and BC'C shaded. (b) D' on the base "
                         "of shaded BC'C.")


@figure("s16-ara-parallelogram", size=(4.8, 1.5), panels=2, ratios=(1.0, 1.05), alt=ALT_ARA_PARALLELOGRAM)
def parallelogram(a, b):
    parallelogram_panel(a, P(0, 0), P(4, 0), P(1.3, 2))
    a.caption = "$D'$ between $A$ and $B$"
    Aa, B, D = P(0, 0), P(2.4, 0), P(3.4, 1.6)
    assert foot(D, Aa, B)[0] > B[0]
    parallelogram_panel(b, Aa, B, D, overlap=True)
    b.caption = "$D'$ beyond $B$"


ALT_ARA_TRIANGLE = ("(a) Shaded ABC, C above A, dashed CD and BD; diagonals AD and BC cross at M, one tick on each "
                    "half of AD, two on each half of BC. (b) Shaded ABC, AB marked b; dashed height CH, marked h, "
                    "perpendicular to AB extended.")


@figure("s16-ara-triangle", size=(4.5, 1.5), panels=2, alt=ALT_ARA_TRIANGLE)
def triangle(a, b):
    Aa, B, C = P(0, 0), P(4, 0), P(1.3, 2.2)
    M = mid(B, C)
    D = 2 * M - Aa
    assert abs(dist(Aa, B) - dist(C, D)) < TOL and abs((D - C)[1]) < TOL
    assert congruent((Aa, B, C), (D, C, B)) and abs(2 * area(Aa, B, C) - area(Aa, B, D, C)) < TOL
    a.polygon([Aa, B, C], fill=tint("series1", 0.8), color="series1", width=1.2)
    a.polygon([B, D, C], dash="dashed")
    a.segment(Aa, D, dash="dotted")
    a.equal_marks(Aa, M, 1)
    a.equal_marks(M, D, 1)
    a.equal_marks(B, M, 2)
    a.equal_marks(M, C, 2)
    names(a, [(Aa, "A", "below left"), (B, "B", "below right"), (C, "C", "above left"), (D, "D", "above right"),
              (M, "M", "above")])
    a.caption = "half of $ABDC$"
    Aa, B, C = P(0, 0), P(2.5, 0), P(4, 2)
    H = foot(C, Aa, B)
    assert H[0] > B[0]
    b.polygon([Aa, B, C], fill=tint("series1", 0.8), color="series1", width=1.2)
    b.segment(B, H, dash="dashed")
    b.segment(C, H, dash="dashed")
    b.right_angle(H, B, C, s=5)
    b.label(mid(C, H), "h", pos="right")
    b.brace(B, Aa, "b")
    names(b, [(Aa, "A", "above left"), (B, "B", "above"), (C, "C", "above"), (H, "H", "below right")])
    b.caption = "the height outside"


ALT_ARA_TRAPEZOID = ("The trapezoid ABCD, AB at the bottom marked a, DC at the top marked c, split by AC into two "
                     "shaded triangles. A dashed height h drops from C to AB with a right-angle mark; another rises "
                     "at A to a dotted extension of DC.")


@figure("s16-ara-trapezoid", size=(2.6, 1.4), alt=ALT_ARA_TRAPEZOID)
def trapezoid(c):
    Aa, B, C, D = P(0, 0), P(5, 0), P(3.8, 2), P(1, 2)
    h = 2.0
    assert abs(area(Aa, B, C, D) - (5 + 2.8) / 2 * h) < TOL
    c.polygon([Aa, B, C], fill=tint("series1", 0.8), width=0.6)
    c.polygon([Aa, C, D], fill=tint("series2", 0.8), width=0.6)
    c.polygon([Aa, B, C, D], width=1.2)
    Cf = P(3.8, 0)
    c.segment(C, Cf, dash="dashed")
    c.right_angle(Cf, B, C, s=5)
    c.label(mid(C, Cf), "h", pos="right")
    c.segment(Aa, P(0, 2), dash="dashed")
    c.segment(P(0, 2), D, dash="dotted")
    c.label(P(0, 1), "h", pos="left")
    c.brace(B, Aa, "a")
    c.label(mid(D, C), "c", pos="above")
    names(c, [(Aa, "A", "below left"), (B, "B", "below right"), (C, "C", "above right"), (D, "D", "above")])


ALT_ARA_SAME_BASE = ("(a) AB and, above it, a line m through P, Q and R; the triangles ABP, ABQ and ABR are in "
                     "three colours. (b) The quadrilateral ABCD with AB extended to E, dashed BD and CE, and AED "
                     "shaded. Label: CE parallel to BD.")


@figure("s16-ara-same-base", size=(4.8, 1.6), panels=2, alt=ALT_ARA_SAME_BASE)
def same_base(a, b):
    Aa, B = P(0, 0), P(3, 0)
    tops = [P(0.6, 1.8), P(2.2, 1.8), P(4.4, 1.8)]
    areas = [area(Aa, B, t) for t in tops]
    assert max(areas) - min(areas) < TOL
    a.path([P(-0.4, 1.8), P(4.9, 1.8)], color="muted")
    a.label(P(4.9, 1.8), "m", pos="right")
    for i, t in enumerate(tops):
        a.polygon([Aa, B, t], color=f"series{i + 1}", width=1.1)
    names(a, [(Aa, "A", "below left"), (B, "B", "below right"), (tops[0], "P", "above"), (tops[1], "Q", "above"),
              (tops[2], "R", "above")])
    a.caption = "equal areas"
    Aa, B, C, D = P(0, 0), P(3, 0), P(3.6, 1.6), P(0.7, 2.3)
    E = meet(C, C + (D - B), Aa, B)
    assert E[0] > B[0]
    assert abs(area(B, C, D) - area(B, E, D)) < TOL and abs(area(Aa, B, C, D) - area(Aa, E, D)) < TOL
    b.polygon([Aa, E, D], fill=tint("series2", 0.8), color="series2")
    b.polygon([Aa, B, C, D], color="series1", width=1.2)
    b.segment(B, D, dash="dashed")
    b.segment(C, E, dash="dashed")
    names(b, [(Aa, "A", "below left"), (B, "B", "below"), (C, "C", "right"), (D, "D", "above"),
              (E, "E", "below right")])
    b.caption = "$CE \\parallel BD$"
