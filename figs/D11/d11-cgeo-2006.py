"""D11, Chapter 10, fig:cgeo-2006. The regular polygon of IMO 2006, Problem 2, with 12 corners in place of 2006.

Left: the regular 12-gon cut into 10 triangles by 9 diagonals. The six shaded triangles have two good sides (sides
with an odd number of polygon sides on each part of the boundary) that are equal: each one is cut off by a diagonal
that skips one corner. The other diagonals cut the inner hexagon into four triangles. Right: the step of the proof.
A diagonal AB cuts off a part of the boundary with 6 sides, and the triangle ABC on AB has its corner C on this part.
The arcs from A to C and from C to B have a and b sides, here a = b = 3, so AC = CB and both sides are good. The
method: the program checks that the left dissection has 9 diagonals and 6 such triangles, and finds by dynamic
programming over all dissections of the regular 2m-gon, for m = 2 to 9, that the largest number of such triangles is m.
"""

import functools
import math

from mhb.figlib import FULL, figure

N = 12


def iso_good(n, i, j, k):
    arcs = sorted([j - i, k - j, n - (k - i)])
    odd = [a for a in arcs if a % 2 == 1]
    return len(odd) == 2 and odd[0] == odd[1]


def best(n):
    @functools.lru_cache(maxsize=None)
    def f(i, k):
        if k - i < 2:
            return 0
        return max(f(i, j) + f(j, k) + iso_good(n, i, j, k) for j in range(i + 1, k))
    return f(0, n - 1)


for m in range(2, 10):
    assert best(2 * m) == m

OUTER = [(2 * t, 2 * t + 1, (2 * t + 2) % N) for t in range(N // 2)]
INNER = [(0, 2, 4), (0, 4, 6), (0, 6, 8), (0, 8, 10)]
TRIS = OUTER + INNER
DIAGS = {tuple(sorted((a, c))) for a, b, c in OUTER} | {(0, 4), (0, 6), (0, 8)}
assert len(TRIS) == N - 2 and len(DIAGS) == N - 3
assert sum(iso_good(N, *sorted(t)) for t in TRIS) == N // 2
assert [iso_good(N, *sorted(t)) for t in TRIS] == [True] * 6 + [False] * 4

V = [(math.cos(math.radians(90 + 360 * i / N)), math.sin(math.radians(90 + 360 * i / N))) for i in range(N)]
A_, B_, C_ = 3, 9, 6
assert B_ - A_ == 6 and iso_good(N, A_, C_, B_) and C_ - A_ == B_ - C_ == 3

ALT = ("Left: a regular polygon with twelve corners. Six small triangles, each formed by three consecutive corners, "
       "are shaded; four more triangles fill the hexagon inside. Right: the same polygon with one diagonal AB that "
       "cuts off six sides, and a triangle ABC whose corner C is the middle corner of that part; the sides AC and CB "
       "carry equal marks.")


@figure("d11-cgeo-2006", size=(FULL, 2.4), panels=2, alt=ALT)
def poly2006(left, right):
    for a, b, c in OUTER:
        left.polygon([V[a], V[b], V[c], V[a]], fill="light", color="light", width=0.3)
    left.polygon(V + V[:1], color="ink", width=1.1)
    for a, c in sorted(DIAGS):
        left.segment(V[a], V[c], color="ink", width=0.6)
    for p in V:
        left.point(p, r=1.6)
    right.polygon(V + V[:1], color="ink", width=1.1)
    right.polygon([V[A_], V[C_], V[B_], V[A_]], fill="light", color="ink", width=0.9)
    right.segment(V[A_], V[B_], color="accent", width=1.3)
    right.equal_marks(V[A_], V[C_])
    right.equal_marks(V[C_], V[B_])
    for p in V:
        right.point(p, r=1.6)
    right.label(V[A_], "A", pos="left")
    right.label(V[B_], "B", pos="right")
    right.label(V[C_], "C", pos="below")
