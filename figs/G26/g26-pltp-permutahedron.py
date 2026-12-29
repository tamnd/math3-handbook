"""G26, Chapter 3, fig:pltp-permutahedron. The permutahedron for n = 4, drawn in the hyperplane x1 + x2 + x3 + x4 = 10.

The vertices are the 24 orderings of (1, 2, 3, 4). Two vertices span an edge when they differ by an exchange of two
values that differ by 1. The facets are the sets where the sum of the coordinates in S is 1 + ... + |S|, for the
14 nonempty proper subsets S. The program checks the counts 24, 36 and 14, that the facets are 8 hexagons and
6 squares, and that each edge lies in exactly two facets. It draws the solid from a fixed direction, with an edge
dashed when both of its facets face away from the viewer.
"""

import math
from itertools import combinations, permutations

from mhb.figlib import FULL, figure

N = 4
VERTS = list(permutations(range(1, N + 1)))
EDGES = [(p, q) for p, q in combinations(VERTS, 2)
         if sum(a != b for a, b in zip(p, q)) == 2 and sorted(abs(a - b) for a, b in zip(p, q) if a != b) == [1, 1]]
SUBSETS = [S for k in range(1, N) for S in combinations(range(N), k)]
FACETS = {S: [p for p in VERTS if sum(p[i] for i in S) == len(S) * (len(S) + 1) // 2] for S in SUBSETS}
assert len(VERTS) == 24 and len(EDGES) == 36 and len(FACETS) == 14
assert sorted(len(v) for v in FACETS.values()) == [4] * 6 + [6] * 8
for p, q in EDGES:
    assert sum(1 for S in SUBSETS if p in FACETS[S] and q in FACETS[S]) == 2
assert len(VERTS) - len(EDGES) + len(FACETS) == 2


def unit(v):
    n = math.sqrt(sum(c * c for c in v))
    return [c / n for c in v]


B = [unit((1, -1, 0, 0)), unit((1, 1, -2, 0)), unit((1, 1, 1, -3))]


def to3(x):
    return [sum((x[i] - 2.5) * b[i] for i in range(N)) for b in B]


D = unit((0.45, -0.8, 0.55))  # toward the viewer, in the 3D coordinates
E1 = unit((D[1], -D[0], 0.0))
E2 = [D[1] * E1[2] - D[2] * E1[1], D[2] * E1[0] - D[0] * E1[2], D[0] * E1[1] - D[1] * E1[0]]


def screen(x):
    y = to3(x)
    return (sum(a * b for a, b in zip(y, E1)), sum(a * b for a, b in zip(y, E2)))


def normal3(S):
    # outer normal of the facet of S in 3D: the facet minimizes the sum over S
    return to3([2.5 - (1 if i in S else 0) for i in range(N)])


FRONT = {S: sum(a * b for a, b in zip(normal3(S), D)) > 0 for S in SUBSETS}
assert 0 < sum(FRONT.values()) < 14
DARK = [next(S for S in SUBSETS if FRONT[S] and len(FACETS[S]) == k) for k in (4, 6)]

ALT = ("A solid with 24 corners, projected onto the page: the permutahedron for n = 4. Its faces are 8 regular hexagons "
       "and 6 squares; the front faces are shaded, and the edges at the back are dashed. One square face and one "
       "hexagonal face have a second color.")


@figure("g26-pltp-permutahedron", size=(FULL * 0.6, 2.8), alt=ALT)
def permutahedron(ax):
    for S in SUBSETS:
        if FRONT[S]:
            pts = FACETS[S]
            c = [sum(screen(p)[k] for p in pts) / len(pts) for k in range(2)]
            ring = sorted(pts, key=lambda p: math.atan2(screen(p)[1] - c[1], screen(p)[0] - c[0]))
            dark = S in DARK
            ax.region([screen(p) for p in ring], color="accent" if dark else "muted", edge=None)
    for p, q in EDGES:
        hidden = not any(FRONT[S] for S in SUBSETS if p in FACETS[S] and q in FACETS[S])
        ax.segment(screen(p), screen(q), color="ink", width=0.6, dash="dashed" if hidden else "solid")
    for p in VERTS:
        ax.point(screen(p), r=0.8)
