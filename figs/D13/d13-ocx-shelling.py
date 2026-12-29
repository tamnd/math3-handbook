"""D13, Chapter 7, fig:ocx-shelling. A flat drawing of the boundary of the octahedron, with the facet F_j of the
shelling of ex:ocx-octahedron marked in each triangle. Checked: the restrictions of the order N12, N23, N34, N41,
S12, S23, S34, S41 are the empty set, {3}, {4}, {1, 4}, {S}, {S, 3}, {S, 4}, {S, 1, 4}; each face of F_j that lies
in an earlier facet lies in a face F_j minus a vertex that lies in an earlier facet; only F_8 is closing; reduced
Euler characteristic -1 + 6 - 12 + 8 = 1; an edge of two inner triangles has them on its two sides, an edge of one
inner triangle is an edge of S41, and the seven areas add up to the area of the outer triangle S41."""

import math
from itertools import combinations

from mhb.figlib import figure

FACETS = [frozenset(("N",) + p) if k < 4 else frozenset(("S",) + p)
          for k, p in enumerate([("1", "2"), ("2", "3"), ("3", "4"), ("4", "1")] * 2)]


def faces(f):
    return {frozenset(s) for k in range(len(f) + 1) for s in combinations(sorted(f), k)}


REST = []
for j, f in enumerate(FACETS):
    old = set().union(*(faces(g) for g in FACETS[:j]))
    big = [f - {v} for v in f if f - {v} in old]
    assert all(any(g <= h for h in big) for g in faces(f) & old), j
    REST.append(frozenset(v for v in f if f - {v} in old))
assert REST == [frozenset(s) for s in ("", "3", "4", "14", "S", "S3", "S4", "S14")]
assert [r == f for r, f in zip(REST, FACETS)] == [False] * 7 + [True]
ALL = set().union(*(faces(f) for f in FACETS))
assert [sum(1 for g in ALL if len(g) == k) for k in range(4)] == [1, 6, 12, 8]

R, r = 3.0, 0.75
C30 = math.cos(math.radians(30))
AT = {"S": (0.0, R), "4": (-R * C30, -R / 2), "1": (R * C30, -R / 2),
      "N": (0.0, -r), "2": (r * C30, r / 2), "3": (-r * C30, r / 2)}


def area(f):
    (ax, ay), (bx, by), (cx, cy) = (AT[v] for v in sorted(f))
    return ((bx - ax) * (cy - ay) - (by - ay) * (cx - ax)) / 2


def side(e, v):
    """The sign of the point of v against the line through the edge e."""
    (ax, ay), (bx, by) = (AT[u] for u in sorted(e))
    cx, cy = AT[v]
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax) > 0


INNER = FACETS[:7]
assert all(abs(area(f)) > 0.3 for f in INNER)
for e in {frozenset(e) for f in INNER for e in combinations(f, 2)}:
    third = [next(iter(f - e)) for f in INNER if e <= f]
    assert len(third) == 2 and side(e, third[0]) != side(e, third[1]) or len(third) == 1 and e <= FACETS[7]
assert abs(sum(abs(area(f)) for f in INNER) - abs(area(FACETS[7]))) < 1e-9
EDGES = sorted({tuple(sorted(e)) for f in FACETS for e in combinations(f, 2)})
assert len(EDGES) == 12
OUT = {"S": "above", "4": "below left", "1": "below right", "N": "below", "2": 30, "3": 150}

ALT = ("A large triangle with the corners S at the top, 4 at the bottom left and 1 at the bottom right. Inside it is "
       "a small triangle that points down, with the corners N at the bottom, 2 at the upper right and 3 at the upper "
       "left. Segments join N to 4 and 1, 2 to S and 1, and 3 to S and 4. This cuts the large triangle into seven "
       "triangles, marked F1 to F7: N12 is F1, N23 is F2, N34 is F3, N41 is F4, S12 is F5, S23 is F6 and S34 is F7. "
       "The mark F8, for S41, is below the large triangle.")


@figure("d13-ocx-shelling", size=(3.2, 3.0), aspect="equal", alt=ALT)
def draw(c):
    for p, q in EDGES:
        c.segment(AT[p], AT[q], width=0.8, color="ink")
    for v, xy in AT.items():
        c.point(xy, label=v, pos=OUT[v], r=1.8, color="ink", lcolor="ink", size="scriptsize")
    for j, f in enumerate(FACETS[:7]):
        x = sum(AT[v][0] for v in f) / 3
        y = sum(AT[v][1] for v in f) / 3
        c.label((x, y), f"F_{j + 1}", pos="center", color="accent", size="scriptsize")
    c.label((0.0, -R / 2 - 0.45), "F_8", pos="center", color="accent", size="scriptsize")
