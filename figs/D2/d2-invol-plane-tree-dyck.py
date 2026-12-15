"""D2, Chapter 1, fig:invol-plane-tree-dyck. A plane tree with five edges and the Dyck path of its contour.

Walk around the plane tree from the root, keeping the tree on the right hand (down the leftmost edge first). Write U
when the walk goes down an edge, away from the root, and D when it comes back up. Each edge is walked twice, once
down and once up, so it gives one U and the D that matches it. The method: the program walks the tree with the
children (a: (c, d), b: (e)) of the root, records for each edge the positions of its U and its D, checks that the
word is the Dyck path UUDUDDUUDD, that each pair of positions encloses a Dyck path, and that the plane tree read back
from the word is the same tree. Each edge and its two steps have the same colour.
"""

from mhb.figlib import FULL, figure, style

TREE = ("r", [("a", [("c", []), ("d", [])]), ("b", [("e", [])])])
EDGES = []      # (parent, child, index of U, index of D), indices from 1
WORD = []


def walk(node):
    name, kids = node
    for kid in kids:
        WORD.append("U")
        up = len(WORD)
        walk(kid)
        WORD.append("D")
        EDGES.append((name, kid[0], up, len(WORD)))


walk(TREE)
WORD = "".join(WORD)
assert WORD == "UUDUDDUUDD"
for _, _, i, j in EDGES:
    inner = WORD[i:j - 1]
    h = 0
    for s in inner:
        h += 1 if s == "U" else -1
        assert h >= 0
    assert h == 0
assert sorted((i, j) for _, _, i, j in EDGES) == [(1, 6), (2, 3), (4, 5), (7, 10), (8, 9)]

POS = {"r": (0.75, 1.0), "a": (0.3, 0.5), "b": (1.2, 0.5), "c": (0.0, 0.0), "d": (0.6, 0.0), "e": (1.2, 0.0)}
COL = {e[1]: f"series{k + 1}" for k, e in enumerate(sorted(EDGES, key=lambda e: e[2]))}

ALT = ("Left: a tree drawn with its root at the top. The root has two children; the left child has two children and "
       "the right child has one. Each of the five edges has its own colour and carries two numbers, such as 1 and 6 "
       "for the left edge at the root. Right: the path UUDUDDUUDD of ten steps up and down, with each step numbered "
       "and coloured like the edge that gives it.")


@figure("d2-invol-plane-tree-dyck", size=(FULL * 0.85, 1.45), alt=ALT)
def tree_dyck(c):
    for p, q, i, j in EDGES:
        a, b = POS[p], POS[q]
        col = COL[q]
        c.segment(a, b, color=col, width=style.CURVE)
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        side = "left" if b[0] < a[0] else "right" if b[0] > a[0] else "right"
        c.label(mid, f"{i},{j}", pos=side, size="scriptsize", color=col)
    for k, p in POS.items():
        c.point(p, color="ink", r=1.8)
    s, x0 = 0.25, 2.0
    c.segment((x0 - 0.05, 0), (x0 + 10 * s + 0.05, 0), color="muted", width=style.CTRL)
    owner = {}
    for _, q, i, j in EDGES:
        owner[i] = owner[j] = q
    h = 0
    for k, ch in enumerate(WORD, start=1):
        h2 = h + (1 if ch == "U" else -1)
        p, q = (x0 + (k - 1) * s, h * s), (x0 + k * s, h2 * s)
        c.segment(p, q, color=COL[owner[k]], width=style.CURVE)
        c.label(((p[0] + q[0]) / 2, -0.02), str(k), pos="below", size="scriptsize", color=COL[owner[k]])
        h = h2
