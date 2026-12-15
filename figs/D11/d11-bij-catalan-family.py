"""D11, Chapter 7, fig:bij-catalan-family. The five Catalan objects of each of four kinds for n = 3.

A column for each of the five Dyck words of length 6. Under each word are its binary tree, its bracketing of the
product abcd and its triangulation of a pentagon, by the maps of Section 2: the tree of a word is cut at the first
return, the bracketing of a tree makes each node the product of its left and right parts, and the triangle of the root
stands on the base side. The method: the program builds all three from each word with the helpers of _d11.py and
checks that the five trees, the five bracketings and the five triangulations are all different, that each
triangulation has 3 triangles, and that the side of the pentagon from corner i - 1 to corner i carries the i-th
letter of the bracketing.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import dyck_points, dyck_words, parse_dyck, tree_bracket, tree_layout, tree_triangles  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

N = 3
WORDS = dyck_words(N)
TREES = [parse_dyck(w) for w in WORDS]
BRACKETS = [tree_bracket(t) for t in TREES]
TRIS = [sorted(tree_triangles(t)) for t in TREES]
assert len(WORDS) == 5 and len(set(map(str, TREES))) == 5 and len(set(BRACKETS)) == 5
assert len({tuple(x) for x in TRIS}) == 5 and all(len(x) == N for x in TRIS)


def product(t, i, j):
    """The bracketing of the leaves i + 1, ..., j that the side (i, j) carries in triangulation t."""
    if j == i + 1:
        return "abcd"[i]
    (k,) = [x[1] for x in t if (x[0], x[2]) == (i, j)]
    return "(" + product(t, i, k) + product(t, k, j) + ")"


assert all(product(TRIS[c], 0, N + 1) == BRACKETS[c] for c in range(5))

ALT = ("A table with five columns, one for each Dyck path of length 6: UDUDUD, UDUUDD, UUDDUD, UUDUDD, UUUDDD. Under "
       "each path are its binary tree with three nodes, its bracketing of abcd, and a pentagon with two diagonals. "
       "The bracketings are (a(b(cd))), (a((bc)d)), ((ab)(cd)), ((a(bc))d) and (((ab)c)d).")

M = N + 2
TH = 360 / M
CORNER = [(0.42 * math.cos(math.radians(270 - TH / 2 - i * TH)), 0.42 * math.sin(math.radians(270 - TH / 2 - i * TH)))
          for i in range(M)]
W = 1.45


@figure("d11-bij-catalan-family", size=(FULL, 3.4), alt=ALT)
def family(c):
    for col, (w, t, b, tri) in enumerate(zip(WORDS, TREES, BRACKETS, TRIS)):
        x0 = col * W
        pts = dyck_points(w, x0=x0 + 0.06, y0=2.55, s=0.18)
        c.segment((x0 + 0.06, 2.55), (x0 + 0.06 + 6 * 0.18, 2.55), color=tint("ink", 0.5), width=0.3)
        c.path(pts, color="ink", width=1.0)
        c.label((x0 + 0.6, 2.42), w, pos="below", size="scriptsize", math=False)
        places, edges, root = tree_layout(t, dx=0.22, dy=0.28)
        shift = x0 + 0.6 - root[0]
        for p, q in edges:
            c.segment((p[0] + shift, p[1] + 1.95), (q[0] + shift, q[1] + 1.95), color="accent", width=1.0)
        for p in places:
            c.point((p[0] + shift, p[1] + 1.95), r=1.8, color="accent")
        c.label((x0 + 0.6, 0.95), b, pos="center", size="footnotesize")
        cx, cy = x0 + 0.6, 0.15
        poly = [(cx + p[0], cy + p[1]) for p in CORNER]
        c.polygon(poly, color="ink", width=0.6)
        for (i, k, j) in tri:
            for a, bb in ((i, k), (k, j)):
                if bb - a > 1:
                    c.segment(poly[a], poly[bb], color="accent", width=1.0)
    for name, y in (("path", 2.7), ("tree", 1.95), ("brackets", 0.95), ("triangles", 0.15)):
        c.label((-0.15, y), r"\text{" + name + "}", pos="left", size="scriptsize")
