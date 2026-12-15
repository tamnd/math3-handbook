"""D11, Chapter 7, fig:bij-opening. One Catalan object in three forms: a triangulation, a binary tree, a Dyck path.

The hexagon has the corners 0, 1, ..., 5 and the base side from 0 to 5. The triangle on the base is the root of a
binary tree; the triangle across its left side is the left child and the triangle across its right side is the right
child. The tree has the Dyck word U w(L) D w(R) of D1, Chapter 7. The method: the program builds the tree of the word
UUDUDDUD with the helpers of _d11.py, builds the triangulation of the tree, and checks that it has 4 triangles with
3 diagonals that do not cross, that the word of the tree is the word we started from, and that the tree read back from
the triangles is the same tree.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import dyck_points, parse_dyck, tree_layout, tree_size, tree_triangles, tree_word  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

WORD = "UUDUDDUD"
T = parse_dyck(WORD)
N = tree_size(T)
TRI = tree_triangles(T)
assert N == 4 and tree_word(T) == WORD and len(TRI) == N
DIAG = sorted({e for (i, k, j) in TRI for e in ((i, k), (k, j), (i, j)) if e[1] - e[0] > 1 and e != (0, N + 1)})
assert len(DIAG) == N - 1
assert not any(a < c < b < d for (a, b) in DIAG for (c, d) in DIAG)


def back(i, j):
    """The tree of the polygon i, ..., j, read from the triangles."""
    if j == i + 1:
        return None
    (k,) = [t[1] for t in TRI if (t[0], t[2]) == (i, j)]
    return (back(i, k), back(k, j))


assert back(0, N + 1) == T

ALT = ("Three panels. Left: a hexagon with corners 0 to 5, base side 0 to 5 at the bottom, cut into four triangles by "
       "the diagonals 1-3, 0-3 and 3-5. A dot in each triangle and orange edges between neighbouring triangles form "
       "a binary tree whose root is the triangle on the base. Middle: the same binary tree with four nodes drawn in "
       "the usual way. Right: its Dyck path UUDUDDUD, which rises and falls between heights 0 and 2.")

M = N + 2
TH = 360 / M
CORNER = [(math.cos(math.radians(270 - TH / 2 - i * TH)), math.sin(math.radians(270 - TH / 2 - i * TH)))
          for i in range(M)]


def centroid(t):
    return tuple(sum(CORNER[v][c] for v in t) / 3 for c in range(2))


@figure("d11-bij-opening", size=(FULL, 2.0), panels=3, ratios=(1.0, 1.0, 1.4), share=False, alt=ALT)
def opening(left, mid, right):
    c = left
    c.polygon(CORNER, color="ink", width=0.8)
    for a, b in DIAG:
        c.segment(CORNER[a], CORNER[b], color=tint("ink", 0.4), width=0.6)
    for i, p in enumerate(CORNER):
        c.label((1.18 * p[0], 1.18 * p[1]), str(i), pos="center", size="scriptsize")
    cen = {t: centroid(t) for t in TRI}
    for (i, k, j) in TRI:
        for (a, b) in ((i, k), (k, j)):
            for t in TRI:
                if (t[0], t[2]) == (a, b):
                    c.segment(cen[(i, k, j)], cen[t], color="accent", width=1.2)
    for t in TRI:
        c.point(cen[t], r=2.2, color="accent")
    c.label(((CORNER[0][0] + CORNER[-1][0]) / 2, CORNER[0][1] - 0.08), r"\text{base}", pos="below", size="scriptsize")

    places, edges, root = tree_layout(T, dx=0.5, dy=0.55)
    for p, q in edges:
        mid.segment(p, q, color="accent", width=1.2)
    for p in places:
        mid.point(p, r=2.2, color="accent")
    mid.label(root, r"\text{root}", pos="above", size="scriptsize")

    pts = dyck_points(WORD, s=0.42)
    right.segment((0, 0), (len(WORD) * 0.42, 0), color=tint("ink", 0.5), width=0.4)
    right.path(pts, color="ink", width=1.1)
    for p in pts:
        right.point(p, r=1.3)
    for i, ch in enumerate(WORD):
        right.label((0.42 * i + 0.21, -0.12), ch, pos="below", size="scriptsize", math=False)
