"""N3, Chapter 1, fig:ms-hamming-cube.

The eight words of length 3 over {0, 1} as the corners of a cube: two words are joined by an edge when they differ in
one place. The Hamming distance of two words is the least number of edges on a path between them. The ball of
radius 1 about 000 (the word and its three neighbours) is marked, and a shortest path from 000 to 111 has 3 edges.

The method: the corner of a word is the point whose coordinates are its letters; the program draws an edge between
two words exactly when their Hamming distance is 1, and checks that the graph distance (by breadth-first search)
equals the Hamming distance for every pair.
"""

import itertools
from collections import deque

from mhb.figlib import FULL, figure

WORDS = ["".join(w) for w in itertools.product("01", repeat=3)]


def ham(u, v):
    return sum(a != b for a, b in zip(u, v))


EDGES = [(u, v) for u, v in itertools.combinations(WORDS, 2) if ham(u, v) == 1]
assert len(EDGES) == 12


def bfs(s):
    dist, todo = {s: 0}, deque([s])
    while todo:
        u = todo.popleft()
        for a, b in EDGES:
            for x, y in ((a, b), (b, a)):
                if x == u and y not in dist:
                    dist[y] = dist[u] + 1
                    todo.append(y)
    return dist


assert all(bfs(u)[v] == ham(u, v) for u in WORDS for v in WORDS)
BALL = [w for w in WORDS if ham(w, "000") <= 1]
PATH = ["000", "100", "110", "111"]
assert len(BALL) == 4 and all(ham(PATH[i], PATH[i + 1]) == 1 for i in range(3))
ALT = ("A cube drawn in perspective with its eight corners labelled by the words 000 to 111; the corner of a word has "
       "the letters of the word as coordinates. The twelve edges join words that differ in one letter. The corner "
       "000 and its three neighbours 100, 010 and 001 are filled, and a thick path 000, 100, 110, 111 of three edges "
       "runs to the opposite corner.")


@figure("n3-ms-hamming-cube", size=(FULL, 2.3), view=(-62, 20), alt=ALT)
def cube(c):
    def P(w):
        return tuple(float(ch) for ch in w)

    for u, v in EDGES:
        c.segment3(P(u), P(v), color="muted", width=0.6)
    for i in range(3):
        c.segment3(P(PATH[i]), P(PATH[i + 1]), color="accent", width=1.6)
    pos = {"000": "below left", "100": "below left", "010": "below right", "001": "above left",
           "110": "below right", "101": "above left", "011": "above right", "111": "above right"}
    for w in WORDS:
        c.point(P(w), r"\mathtt{" + w + "}", pos=pos[w], color="accent" if w in BALL else "ink",
                hollow=w not in BALL, r=2.2)
