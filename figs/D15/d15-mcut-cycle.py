"""D15, Chapter 1, fig:mcut-cycle. The 15 minimum cuts of the cycle C_6, one for each pair of edges.

The program lists the cuts of C_6 by a search over all 31 of them and checks that exactly 15 have 2 edges, the
minimum, and that they are the C(6, 2) pairs of edges: two edges cut the cycle into two paths, and these are the two
sides. It also computes the exact law of the contraction algorithm on C_6 by a table over the partitions and checks
that each of the 15 cuts comes out with probability 1/15.
"""

from fractions import Fraction
from itertools import combinations
from math import cos, pi, sin

from mhb.figlib import FULL, figure, style

N = 6
EDGES = [(i, (i + 1) % N) for i in range(N)]


def size(side):
    return sum(1 for a, b in EDGES if (a in side) != (b in side))


CUTS = [frozenset(s) for k in range(1, N) for s in combinations(range(1, N), k)]   # the side without vertex 0
assert len(CUTS) == 31
MIN = [s for s in CUTS if size(s) == 2]
assert len(MIN) == 15 and min(size(s) for s in CUTS) == 2
PAIRS = list(combinations(range(N), 2))
SIDE = {}
for i, j in PAIRS:        # cutting the edges i and j leaves the path i+1, ..., j
    path = frozenset(range(i + 1, j + 1))
    side = path if 0 not in path else frozenset(range(N)) - path
    SIDE[i, j] = side
    assert {e for e, (a, b) in enumerate(EDGES) if (a in side) != (b in side)} == {i, j}
assert set(SIDE.values()) == set(MIN)


def law():
    level = {tuple(range(N)): Fraction(1)}
    for _ in range(N - 2):
        nxt = {}
        for lab, p in level.items():
            live = [(a, b) for a, b in EDGES if lab[a] != lab[b]]
            for a, b in live:
                x, y = lab[a], lab[b]
                new = tuple(x if t == y else t for t in lab)
                nxt[new] = nxt.get(new, 0) + p / len(live)
        level = nxt
    out = {}
    for lab, p in level.items():
        side = frozenset(v for v in range(N) if lab[v] != lab[0])
        out[side] = out.get(side, 0) + p
    return out


L = law()
assert set(L) == set(MIN) and all(p == Fraction(1, 15) for p in L.values())

ALT = ("Fifteen small hexagons in three rows of five. Each is the cycle on six vertices, and in each two of its six "
       "edges are thick and colored; the fifteen hexagons show the fifteen ways to choose the two edges. The two "
       "colored edges cut the hexagon into two paths: the vertices of one path are filled dots and those of the "
       "other are hollow dots.")

CUT = "series2"
R = 0.36


@figure("d15-mcut-cycle", size=(FULL, 2.6), aspect="equal", alt=ALT)
def draw(c):
    for k, (i, j) in enumerate(PAIRS):
        cx, cy = (k % 5) * 1.05, -(k // 5) * 1.0
        pos = [(cx + R * cos(pi / 2 - 2 * pi * v / N), cy + R * sin(pi / 2 - 2 * pi * v / N)) for v in range(N)]
        for e, (a, b) in enumerate(EDGES):
            if e in (i, j):
                c.segment(pos[a], pos[b], color=CUT, width=style.CURVE)
            else:
                c.segment(pos[a], pos[b], width=style.AXIS)
        for v in range(N):
            c.point(pos[v], r=1.9, hollow=v in SIDE[i, j])
