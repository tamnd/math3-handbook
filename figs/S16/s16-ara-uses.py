"""S16, Chapter 10: proofs with areas and the area of any polygon.

fig:ara-median: (a) the median AM cuts the triangle into two halves of equal area; (b) the triangles ADE and ABC
    with the common angle at A, and the segment BE; (c) a point P inside an equilateral triangle and its distances
    x, y, z to the sides.
fig:ara-polygon: (a) the diagonals from A1 cut a convex hexagon into 4 triangles; (b) a polygon with two dents cut
    into triangles by diagonals inside it.
fig:ara-coordinates: the pentagon (1,0), (5,1), (6,4), (3,6), (0,3) in the square with the side 6, and the six
    pieces outside it.

Method: points are numbers. The triangles of (b) of fig:ara-polygon come from ear clipping, and the program checks
that each cut is a diagonal inside the polygon and that the areas of the triangles add up to the area of the
polygon. Each function asserts the equal areas and distances that its caption states.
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


def signed(pts):
    s = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        s += x0 * y1 - x1 * y0
    return s / 2


def area(*pts):
    return abs(signed(pts))


def cross(u, v):
    return float(u[0] * v[1] - u[1] * v[0])


def foot(p, a, b):
    d = (b - a) / np.linalg.norm(b - a)
    return a + float((p - a) @ d) * d


def names(c, pts):
    for p, n, pos in pts:
        c.point(p, n, pos=pos)


ALT_ARA_MEDIAN = ("(a) ABC; M on BC, one tick on each half; AM splits it into two shaded parts. (b) ABC, D on AB, E "
                  "on AC, ADE shaded, EB dashed. (c) Equilateral ABC; perpendiculars x, y, z from P to BC, CA, AB. "
                  "Label: x plus y plus z equals h.")


@figure("s16-ara-median", size=(FULL, 1.55), panels=3, alt=ALT_ARA_MEDIAN)
def median(a, b, c):
    Aa, B, C = P(1.1, 2.4), P(0, 0), P(4, 0)
    M = mid(B, C)
    assert abs(area(Aa, B, M) - area(Aa, M, C)) < TOL and abs(dist(Aa, B) - dist(Aa, C)) > 0.5
    a.polygon([Aa, B, M], fill=tint("series1", 0.8), width=0.6)
    a.polygon([Aa, M, C], fill=tint("series2", 0.8), width=0.6)
    a.equal_marks(B, M, 1)
    a.equal_marks(M, C, 1)
    names(a, [(Aa, "A", "above"), (B, "B", "below left"), (C, "C", "below right"), (M, "M", "below")])
    a.caption = "a median"
    Aa, B, C = P(0, 0), P(4, 0), P(1.5, 2.6)
    D, E = P(2.4, 0), 0.55 * C
    r = area(Aa, D, E) / area(Aa, B, C)
    assert abs(r - dist(Aa, D) * dist(Aa, E) / (dist(Aa, B) * dist(Aa, C))) < TOL
    b.polygon([Aa, B, C], width=1.1)
    b.polygon([Aa, D, E], fill=tint("series1", 0.75), color="series1")
    b.segment(B, E, dash="dashed")
    names(b, [(Aa, "A", "below left"), (B, "B", "below right"), (C, "C", "above"), (D, "D", "below"),
              (E, "E", "above left")])
    b.caption = "a common angle"
    s = 3.2
    Aa, B, C = P(0, 0), P(s, 0), P(s / 2, s * np.sqrt(3) / 2)
    Q = P(1.85, 0.85)
    F = [foot(Q, B, C), foot(Q, C, Aa), foot(Q, Aa, B)]
    h = s * np.sqrt(3) / 2
    assert abs(sum(dist(Q, f) for f in F) - h) < TOL
    c.polygon([Aa, B, C], width=1.1)
    for f, lab, pos, end in zip(F, "xyz", ("above", "above", "right"), (C, Aa, B)):
        c.segment(Q, f, color="series1")
        c.right_angle(f, Q, end, s=3)
        c.label(mid(Q, f), lab, pos=pos, math=True)
    names(c, [(Aa, "A", "below left"), (B, "B", "below right"), (C, "C", "above"), (Q, "P", "below left")])
    c.caption = "$x + y + z = h$"


def inside_diagonal(poly, i, j):
    """True if the segment from vertex i to vertex j lies inside the polygon (no crossing, midpoint inside)."""
    p, q = poly[i], poly[j]
    n = len(poly)
    for k in range(n):
        a, b = poly[k], poly[(k + 1) % n]
        if k in (i, j) or (k + 1) % n in (i, j):
            continue
        d1 = cross(q - p, a - p)
        d2 = cross(q - p, b - p)
        d3 = cross(b - a, p - a)
        d4 = cross(b - a, q - a)
        if d1 * d2 < 0 and d3 * d4 < 0:
            return False
    m = mid(p, q)
    hits = 0
    for k in range(n):
        a, b = poly[k], poly[(k + 1) % n]
        if (a[1] > m[1]) != (b[1] > m[1]):
            x = a[0] + (m[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if x > m[0]:
                hits += 1
    return hits % 2 == 1


def ear_clip(poly):
    idx = list(range(len(poly)))
    tris = []
    while len(idx) > 3:
        for t in range(len(idx)):
            i, j, k = idx[t - 1], idx[t], idx[(t + 1) % len(idx)]
            sub = [poly[m] for m in idx]
            if signed([poly[i], poly[j], poly[k]]) > 0 and inside_diagonal(sub, (t - 1) % len(idx),
                                                                          (t + 1) % len(idx)):
                tris.append((i, j, k))
                idx.pop(t)
                break
        else:
            raise AssertionError("no ear")
    tris.append(tuple(idx))
    return tris


ALT_ARA_POLYGON = ("(a) A convex hexagon A1 to A6, A1 at the bottom left; the diagonals A1A3, A1A4 and A1A5 cut it "
                   "into 4 shaded triangles. (b) A polygon with 7 vertices and two dents in its top between three "
                   "peaks; four diagonals cut it into 5 shaded triangles.")


@figure("s16-ara-polygon", size=(4.6, 1.6), panels=2, alt=ALT_ARA_POLYGON)
def polygon(a, b):
    hexa = [P(np.cos(t) * 1.6 + 1.6, np.sin(t) * 1.25 + 1.25) for t in np.linspace(-2.2, 3.6, 6, endpoint=False)]
    assert signed(hexa) > 0
    fan = [(0, k, k + 1) for k in range(1, 5)]
    assert abs(sum(area(*[hexa[m] for m in t]) for t in fan) - area(*hexa)) < TOL
    for n, (i, j, k) in enumerate(fan):
        a.polygon([hexa[i], hexa[j], hexa[k]], fill=tint(f"series{n % 3 + 1}", 0.82), width=0.6)
    a.polygon(hexa, width=1.1)
    for m, pos in enumerate(("below left", "below right", "right", "above right", "above", "left")):
        a.point(hexa[m], f"A_{m + 1}", pos=pos)
    a.caption = "a convex hexagon"
    poly = [P(0, 0), P(4.4, 0), P(4.4, 2.6), P(3.3, 1.1), P(2.3, 2.6), P(1.4, 1.2), P(0, 2.2)]
    assert signed(poly) > 0
    tris = ear_clip(poly)
    assert len(tris) == len(poly) - 2
    assert abs(sum(area(*[poly[m] for m in t]) for t in tris) - area(*poly)) < TOL
    for n, t in enumerate(tris):
        b.polygon([poly[m] for m in t], fill=tint(f"series{n % 3 + 1}", 0.82), width=0.6)
    b.polygon(poly, width=1.1)
    b.caption = "a polygon with dents"


ALT_ARA_COORDINATES = ("A square on a unit grid holding a pentagon with the vertices labelled (1, 0) and (5, 1) at "
                       "the bottom, (6, 4) at the right, (3, 6) at the top and (0, 3) at the left. Lines from (5, "
                       "1) cut off a small corner square.")


@figure("s16-ara-coordinates", size=(2.2, 2.2), alt=ALT_ARA_COORDINATES)
def coordinates(c):
    pent = [P(1, 0), P(5, 1), P(6, 4), P(3, 6), P(0, 3)]
    pieces = [[P(0, 0), P(1, 0), P(0, 3)], [P(1, 0), P(5, 0), P(5, 1)], [P(5, 0), P(6, 0), P(6, 1), P(5, 1)],
              [P(5, 1), P(6, 1), P(6, 4)], [P(6, 4), P(6, 6), P(3, 6)], [P(0, 3), P(3, 6), P(0, 6)]]
    assert abs(sum(area(*q) for q in pieces) - 13.5) < TOL and abs(area(*pent) - 22.5) < TOL
    assert abs(area(*pent) + 13.5 - 36) < TOL
    c.grid(0, 6, 0, 6, step=1.0)
    for q in pieces:
        c.polygon(q, fill=tint("series2", 0.75), width=0.6)
    c.polygon(pent, color="series1", width=1.3)
    c.polygon([P(0, 0), P(6, 0), P(6, 6), P(0, 6)], width=0.8)
    for v, pos in zip(pent, ("below", "above left", "right", "above", "left")):
        c.point(v, f"({int(v[0])}, {int(v[1])})", pos=pos)
