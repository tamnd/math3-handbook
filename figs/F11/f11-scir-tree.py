"""F11, Chapter 8, fig:scir-tree. The total space of the code family over the figure eight, up to length 3.

The vertices are the reduced words in a and b of length at most 3. The empty word sits at the center. The word wx
sits at the vertex of w moved in the direction of the letter x, right for a, left for a^-1, up for b and down for
b^-1, by a length that halves with each letter. The program lists the reduced words, places them, and checks that
there are 1 + 4 + 12 + 36 = 53 vertices, that no two vertices coincide, and that the edges meet only at their ends
(each edge is a segment from a word to a word one letter longer).
"""

import itertools

import numpy as np

from mhb.figlib import figure

W, H = 3.4, 3.4
O = np.array([1.7, 1.7])
L0 = 0.8
DIRS = {"a": (1, 0), "A": (-1, 0), "b": (0, 1), "B": (0, -1)}   # A and B are the inverse letters
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}

POS = {"": O}
LEVELS = [[""]]
for n in range(3):
    nxt = []
    for w in LEVELS[-1]:
        for x in "aAbB":
            if w and w[-1] == INV[x]:
                continue
            v = w + x
            POS[v] = POS[w] + (L0 / 2 ** n) * np.array(DIRS[x], dtype=float)
            nxt.append(v)
    LEVELS.append(nxt)
assert [len(l) for l in LEVELS] == [1, 4, 12, 36]
pts = list(POS.values())
assert all(np.linalg.norm(p - q) > 0.05 for p, q in itertools.combinations(pts, 2))
EDGES = [(w[:-1], w) for w in POS if w]


def crosses(e, f):
    """Whether two axis-parallel segments share a point that is not a common end."""
    p, q = POS[e[0]], POS[e[1]]
    r, s = POS[f[0]], POS[f[1]]
    ends = {tuple(np.round(p, 9)), tuple(np.round(q, 9))} & {tuple(np.round(r, 9)), tuple(np.round(s, 9))}
    for t in np.linspace(0.02, 0.98, 25):
        x = p + t * (q - p)
        lo, hi = np.minimum(r, s) - 1e-9, np.maximum(r, s) + 1e-9
        if np.all(x >= lo) and np.all(x <= hi) and tuple(np.round(x, 9)) not in ends:
            return True
    return False


assert not any(crosses(e, f) for e, f in itertools.combinations(EDGES, 2))
assert all(0.15 < p[0] < W - 0.15 and 0.15 < p[1] < H - 0.15 for p in pts)
NAMES = {"": r"\varnothing", "a": "a", "A": "a^{-1}", "b": "b", "B": "b^{-1}"}

ALT = ("A tree drawn in the plane. The empty word is at the center. Four edges go right, left, up and down to the "
       "words a, a inverse, b and b inverse. From each of these, three shorter edges go on, and three still "
       "shorter edges after that. The tree has no cycles.")


@figure("f11-scir-tree", size=(W, H), alt=ALT)
def tree(c):
    c.view(0, W, 0, H)
    for u, v in EDGES:
        w = 0.9 if len(v) == 1 else (0.7 if len(v) == 2 else 0.5)
        c.path([POS[u], POS[v]], color="accent" if v[-1] in "aA" else "ink", width=w)
    for v, p in POS.items():
        c.point(p, r=1.8 if len(v) <= 1 else (1.3 if len(v) == 2 else 0.9))
    c.label(O, NAMES[""], pos="below left", size="footnotesize")
    c.label(POS["a"], NAMES["a"], pos="below right", size="footnotesize")
    c.label(POS["A"], NAMES["A"], pos="below left", size="footnotesize")
    c.label(POS["b"], NAMES["b"], pos="above left", size="footnotesize")
    c.label(POS["B"], NAMES["B"], pos="below left", size="footnotesize")
