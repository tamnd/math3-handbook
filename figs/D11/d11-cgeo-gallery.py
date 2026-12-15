"""D11, Chapter 10, fig:cgeo-gallery. The art gallery theorem: Fisk's colouring and the comb.

Left: a polygon with 11 corners, cut into 9 triangles by 8 diagonals. The corners carry three colours (three kinds of
dot), and every triangle has one corner of each colour. The smallest colour class has 3 corners (circled), and
guards at these corners watch the whole polygon. Right: a comb with 4 teeth and 12 corners. No point of the comb
sees the tips of two teeth, so 4 guards are needed, which is 12 / 3. The method: the program checks that both
polygons are simple, triangulates the left one by cutting ears, colours it by putting the ears back, checks the
colours of every triangle and the size of the smallest class, and samples points of the comb to check that none of
them sees two tips.
"""

import itertools

from mhb.figlib import FULL, figure

POLY = [(0.0, 0.0), (2.0, 0.8), (3.2, 0.0), (4.4, 1.2), (3.6, 2.4), (4.6, 3.4), (2.8, 3.6), (2.0, 2.2),
        (1.0, 3.4), (-0.4, 2.6), (0.8, 1.4)]


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def proper(p, q, r, s):
    return cross(p, q, r) * cross(p, q, s) < 0 and cross(r, s, p) * cross(r, s, q) < 0


def simple(poly):
    n = len(poly)
    edges = [(poly[i], poly[(i + 1) % n]) for i in range(n)]
    for (i, e), (j, f) in itertools.combinations(enumerate(edges), 2):
        if j - i in (1, n - 1):
            continue
        if proper(*e, *f):
            return False
    return True


def area2(poly):
    return sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))


assert simple(POLY) and area2(POLY) > 0


def inside_tri(d, a, b, c):
    return cross(a, b, d) > 0 and cross(b, c, d) > 0 and cross(c, a, d) > 0


def ears(poly):
    idx = list(range(len(poly)))
    out = []
    while len(idx) > 3:
        for k in range(len(idx)):
            a, b, c = idx[k - 1], idx[k], idx[(k + 1) % len(idx)]
            if cross(poly[a], poly[b], poly[c]) <= 0:
                continue
            if any(inside_tri(poly[d], poly[a], poly[b], poly[c]) for d in idx if d not in (a, b, c)):
                continue
            out.append((a, b, c))
            idx.remove(b)
            break
        else:
            raise AssertionError("no ear")
    return out, tuple(idx)


EARS, LAST = ears(POLY)
TRIS = EARS + [LAST]
assert len(TRIS) == len(POLY) - 2
COLOUR = {LAST[0]: 0, LAST[1]: 1, LAST[2]: 2}
for a, b, c in reversed(EARS):
    COLOUR[b] = 3 - COLOUR[a] - COLOUR[c]
assert all(sorted(COLOUR[v] for v in t) == [0, 1, 2] for t in TRIS)
CLASSES = [[v for v in COLOUR if COLOUR[v] == k] for k in range(3)]
SMALL = min(CLASSES, key=len)
assert len(SMALL) <= len(POLY) // 3
DIAG = {tuple(sorted((a, c))) for a, b, c in EARS}
assert len(DIAG) == len(POLY) - 3

K, S, H = 4, 0.35, 3.0
COMB = [(0.0, 0.0), (3.0 * K - 1, 0.0), (3.0 * K - 2, H)]
for i in range(K - 2, -1, -1):
    COMB += [(3.0 * i + 3, S), (3.0 * i + 2, S), (3.0 * i + 1, H)]
TIPS = [(3.0 * i + 1, H) for i in range(K)]
assert len(COMB) == 3 * K and simple(COMB) and area2(COMB) > 0


def inside_poly(p, poly):
    c = False
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            c = not c
    return c


def sees(p, t, poly):
    edges = list(zip(poly, poly[1:] + poly[:1]))
    return not any(proper(p, t, a, b) for a, b in edges) and all(
        abs(cross(p, t, a)) > 1e-9 or not (min(p[0], t[0]) < a[0] < max(p[0], t[0])) for a in poly if a != t)


for x in range(0, 1100):
    for y in range(0, 300):
        p = (x * 0.0107 + 0.0013, y * 0.0103 + 0.0017)
        if inside_poly(p, COMB):
            assert sum(sees(p, t, COMB) for t in TIPS) <= 1

ALT = ("Left: a polygon with eleven corners cut into nine triangles by thin lines. Each corner is a dot of one of "
       "three kinds, and the three corners of every triangle have three different kinds; three corners are circled. "
       "Right: a comb, a long thin strip at the bottom with four tall triangular teeth, twelve corners in all.")

MARK = ["series1", "series2", "series3"]


@figure("d11-cgeo-gallery", size=(FULL, 2.4), panels=2, alt=ALT, ratios=(1.0, 1.5))
def gallery(left, right):
    left.polygon(POLY + POLY[:1], fill="light", color="ink", width=1.1)
    for a, c in DIAG:
        left.segment(POLY[a], POLY[c], color="muted", width=0.6)
    for v, p in enumerate(POLY):
        left.point(p, r=2.6, color=MARK[COLOUR[v]], hollow=COLOUR[v] == 1)
    for v in SMALL:
        left.circle(POLY[v], 0.22, color="ink", width=0.7)
    right.polygon(COMB + COMB[:1], fill="light", color="ink", width=1.1)
    for p in COMB:
        right.point(p, r=1.6)
