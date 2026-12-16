"""D3, Chapter 12, fig:kur-opening. The cube drawn twice, and K_{3,3} drawn with one crossing.

(a) The cube Q_3 as a box seen in perspective: the front square, the back square moved up and to the right, and the
four edges between them. (b) The same graph as a square inside a square. (c) K_{3,3} with the parts a_1, a_2, a_3
and b_1, b_2, b_3: the 4-cycle a_1 b_1 a_2 b_2 as a square, a_3 and b_3 inside it, and the one crossing ringed. The
method: the program counts the pairs of edges that cross, with the orientation test on the segments, and checks
the counts 2, 0 and 1 of the caption. It also checks that the three drawings use the right edges.
"""

import math
import os
import sys
from itertools import combinations, product

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, key  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def cross_point(pos, e, f):
    """The point where the segments e and f cross, or None. Edges with a common end never count."""
    if set(e) & set(f):
        return None
    a, b, c, d = pos[e[0]], pos[e[1]], pos[f[0]], pos[f[1]]
    if orient(a, b, c) * orient(a, b, d) >= 0 or orient(c, d, a) * orient(c, d, b) >= 0:
        return None
    t = orient(c, d, a) / (orient(c, d, a) - orient(c, d, b))
    return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))


def crossings(pos, edges):
    return [x for e, f in combinations(edges, 2) if (x := cross_point(pos, e, f))]


# The cube: vertex v is a 3-bit number, two vertices adjacent when they differ in one bit.
CUBE = [(u, v) for u, v in combinations(range(8), 2) if bin(u ^ v).count("1") == 1]
assert len(CUBE) == 12
BOX = {v: ((v & 1) + 0.45 * (v >> 2), ((v >> 1) & 1) + 0.35 * (v >> 2)) for v in range(8)}
NEST = {v: (s * ((v & 1) - 0.5) + 0.5, s * (((v >> 1) & 1) - 0.5) + 0.5) for v in range(8)
        for s in [1.6 if v < 4 else 0.7]}
NEST = {v: (x + 0.05, y + 0.0) for v, (x, y) in NEST.items()}
assert len(crossings(BOX, CUBE)) == 2
assert len(crossings(NEST, CUBE)) == 0

# K_{3,3}: a_1, a_2, a_3 are 0, 1, 2 and b_1, b_2, b_3 are 3, 4, 5.
K33 = [(a, b) for a, b in product(range(3), range(3, 6))]
KPOS = {0: (0.0, 0.0), 3: (1.6, 0.0), 1: (1.6, 1.6), 4: (0.0, 1.6), 2: (0.45, 0.8), 5: (1.15, 0.8)}
X = crossings(KPOS, K33)
assert len(X) == 1
assert min(math.dist(X[0], p) for p in KPOS.values()) > 0.35
NAMES = {0: "a_1", 1: "a_2", 2: "a_3", 3: "b_1", 4: "b_2", 5: "b_3"}
LPOS = {0: "below left", 1: "above right", 2: "left", 3: "below right", 4: "above left", 5: "right"}

ALT = ("Three drawings side by side. (a) A cube drawn as a box: a front square and a back square shifted up and "
       "right, with four edges between them; two back edges cross two front edges. (b) The same eight dots and "
       "twelve edges drawn as a small square inside a large square, with no crossings. (c) The graph K 3,3 drawn as "
       "a square with two extra dots inside it; one crossing is ringed.")


@figure("d3-kur-opening", size=(5.2, 1.9), panels=3, alt=ALT)
def opening(a, b, c):
    w = style.VECTOR
    for cv, pos in ((a, BOX), (b, NEST)):
        for u, v in CUBE:
            edge(cv, pos[u], pos[v], width=w)
        for p in pos.values():
            cv.point(p, r=2.2)
    for u, v in K33:
        edge(c, KPOS[u], KPOS[v], width=w)
    for v, p in KPOS.items():
        c.point(p, NAMES[v], pos=LPOS[v], r=2.2, size="small")
    c.circle(X[0], 0.12, color="accent", width=style.CURVE)
    assert key((2, 3)) in {key(e) for e in K33}
