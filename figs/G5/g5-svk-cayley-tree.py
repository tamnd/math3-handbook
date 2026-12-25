"""G5, Chapter 3, fig:svk-cayley-tree. The Cayley graph of F_2 to the depth 4.

The vertex 1 is at the origin. A reduced word w is drawn at the point reached by the walk that reads w, where the n-th
letter moves by (1/2)^(n-1) to the right (a), up (b), left (a^{-1}) or down (b^{-1}). The program lists the reduced
words of length at most 4, checks that there are 1 + 4 + 12 + 36 + 108 = 161 of them, that no two are drawn at the
same point, and that no two edges of the drawing cross or overlap except at a common end, so the drawing is a tree.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

DEPTH = 4
STEP = {"a": (1, 0), "b": (0, 1), "A": (-1, 0), "B": (0, -1)}
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}

POS = {"": np.zeros(2)}
EDGES = []
frontier = [""]
for n in range(1, DEPTH + 1):
    nxt = []
    for w in frontier:
        for x in "abAB":
            if w and INV[w[-1]] == x:
                continue
            v = w + x
            POS[v] = POS[w] + 0.5 ** (n - 1) * np.array(STEP[x], float)
            EDGES.append((w, v))
            nxt.append(v)
    frontier = nxt
    assert len(frontier) == 4 * 3 ** (n - 1)
assert len(POS) == 161 and len(EDGES) == 160
pts = {tuple(np.round(p, 9)) for p in POS.values()}
assert len(pts) == 161


def meets(e, f):
    """Do two axis-parallel edges share a point other than a common end?"""
    (p, q), (r, s) = [(POS[a], POS[b]) for a, b in (e, f)]
    common = {e[0], e[1]} & {f[0], f[1]}
    lo1, hi1 = np.minimum(p, q), np.maximum(p, q)
    lo2, hi2 = np.minimum(r, s), np.maximum(r, s)
    lo, hi = np.maximum(lo1, lo2), np.minimum(hi1, hi2)
    if np.any(lo > hi + 1e-12):
        return False
    if common:   # they share an end: they may only touch there
        return np.any(hi - lo > 1e-12)
    return True


for e, f in itertools.combinations(EDGES, 2):
    assert not meets(e, f), (e, f)

ALT = ("A tree drawn in the plane. From a centre dot marked 1, four edges go right, up, left and down. From the end "
       "of each, three shorter edges go on in the three other directions, and so on, with four levels of edges in "
       "all, each half as long as the one before. Horizontal edges are coloured and vertical edges black. The ends "
       "of the first four edges are marked a, b, a inverse and b inverse.")


@figure("g5-svk-cayley-tree", size=(FULL * 0.55, 2.6), alt=ALT)
def plot(c):
    for w, v in EDGES:
        n = len(v)
        horiz = v[-1] in "aA"
        c.segment(POS[w], POS[v], color="accent" if horiz else "ink", width=(1.3, 1.0, 0.7, 0.5)[n - 1])
    for w, p in POS.items():
        c.point(p, r=(2.2, 1.6, 1.2, 0.9, 0.6)[len(w)], color="ink")
    c.label(POS[""], "1", pos=45, size="footnotesize")
    for x, pos in (("a", -45), ("b", -45), ("A", 135), ("B", 135)):
        lab = {"a": "a", "b": "b", "A": "a^{-1}", "B": "b^{-1}"}[x]
        c.label(POS[x], lab, pos=pos, size="footnotesize")
