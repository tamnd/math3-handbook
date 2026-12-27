"""C7, Chapter 6, fig:mpol-extension. A hexagon as the shadow of a roof with five faces.

The program finds the corners of the body from its five inequalities, checks that their shadows are the six corners of the
hexagon |s| <= 1, |s| + |t| <= 2, and computes which faces the viewer sees."""

from fractions import Fraction as Q
from itertools import combinations

from mhb.figlib import WIDE, figure, tint

ROWS = [((0, 0, -1), 0), ((1, 0, 1), 1), ((-1, 0, 1), 1), ((0, 1, -1), 1), ((0, -1, -1), 1)]


def det(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


CORNERS = set()
for t in combinations(ROWS, 3):
    m, r = [k[0] for k in t], [k[1] for k in t]
    if d := det(m):
        x = tuple(Q(det([[r[i] if j == k else m[i][j] for j in range(3)] for i in range(3)]), d) for k in range(3))
        if all(dot(a, x) <= b for a, b in ROWS):
            CORNERS.add(x)
ROOF = [(-1, -1, 0), (0, -2, 1), (1, -1, 0), (1, 1, 0), (0, 2, 1), (-1, 1, 0)]
assert CORNERS == set(ROOF)
assert all(abs(s) <= 1 and abs(s) + abs(t) == 2 for s, t, _ in ROOF)
EYE = (1, 0.55, 0.5)  # the direction from the body to the viewer
FACES = [(a, [p for p in ROOF if dot(a, p) == b]) for a, b in ROWS]
assert [len(f) for _, f in FACES] == [4, 4, 4, 3, 3]
EDGES = {}
for a, f in FACES:
    for p, q in combinations(f, 2):
        if sum(p in g and q in g for _, g in FACES) == 2:
            EDGES[p, q] = EDGES.get((p, q), False) or dot(a, EYE) > 0
assert len(EDGES) == 9

ALT = ("A body with six corners floats above a hexagon. The body is a roof: a rectangle at the bottom, two sloping sides that meet in a "
       "horizontal ridge, and a triangle at each end that leans outward. Hidden edges are dashed. Six vertical dotted lines lead from the "
       "corners of the body to the corners of the shaded hexagon.")
FLOOR = -2.1


def flat(p):
    s, t, z = (float(x) for x in p)
    return (t - EYE[1] * s, z - EYE[2] * s)


def ring(ps):
    x, y = sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)
    from math import atan2
    return sorted(ps, key=lambda p: atan2(p[1] - y, p[0] - x))


@figure("c7-mpol-extension", size=(WIDE, 2.7), alt=ALT)
def extension(c):
    c.view(-2.5, 2.5, -2.85, 1.35)
    low = {p: flat((p[0], p[1], FLOOR)) for p in ROOF}
    c.polygon(ring(list(low.values())), fill=tint("accent", 0.75), color="accent", width=1.2)
    for p, q in low.items():
        c.segment(flat(p), q, color="muted", width=0.7, dash="dotted")
        c.point(q, r=1.6, color="accent")
    for a, f in FACES:
        if dot(a, EYE) > 0:
            c.polygon(ring([flat(p) for p in f]), fill=tint("muted", 0.86 if a[0] else 0.7), color=None)
    for (p, q), seen in EDGES.items():
        c.segment(flat(p), flat(q), color="ink" if seen else "muted", width=1.3 if seen else 0.7, dash="solid" if seen else "dashed")
    for p in ROOF:
        c.point(flat(p), r=1.8)
