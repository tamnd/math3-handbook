"""N20, Chapter 4, fig:rcfb-continua. A tree and a closed path that goes along each edge two times.

The path keeps the distance 0.09 from the edges, on their right side. The program checks that the walk uses each edge once in each
direction and that every corner of the path has the right distance from the two edges at it.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

V = {0: (0, 0), 1: (1.3, 0.35), 2: (2.7, 0.1), 3: (3.9, 0.6), 4: (1.0, 1.55), 5: (0.2, 2.1), 6: (1.9, 2.15), 7: (2.5, -1.0),
     8: (3.4, 1.7)}
V = {k: np.array(p, float) for k, p in V.items()}
EDGES = [(0, 1), (1, 2), (2, 3), (1, 4), (4, 5), (4, 6), (2, 7), (3, 8)]
LAST = (3, 8)
NEAR = {k: [b if a == k else a for a, b in EDGES if k in (a, b)] for k in V}
D = 0.09


def unit(a, b):
    d = V[b] - V[a]
    return d / np.linalg.norm(d)


def right(d):
    return np.array([d[1], -d[0]])


def after(u, v):
    """The next vertex of the walk that comes from u to v: the first edge counterclockwise from the edge back to u."""
    def turn(w):
        b, d = unit(v, u), unit(v, w)
        a = math.atan2(b[0] * d[1] - b[1] * d[0], b @ d) % (2 * math.pi)
        return a if a > 1e-9 else 2 * math.pi
    return min(NEAR[v], key=turn)


WALK, u, v = [], 0, 1
while not WALK or (u, v) != WALK[0]:
    WALK.append((u, v))
    u, v = v, after(u, v)
assert sorted(WALK) == sorted(EDGES + [(b, a) for a, b in EDGES])
PATH = []
for (u, v), (_, w) in zip(WALK, WALK[1:] + WALK[:1]):
    d, e = unit(u, v), unit(v, w)
    if w == u:                                   # a tip: a half circle around it
        n = right(d)
        PATH += [V[v] + D * (math.cos(a) * n + math.sin(a) * d) for a in np.linspace(0, math.pi, 13)]
    else:
        p = np.linalg.solve(np.array([right(d), right(e)]), np.array([D, D]))
        assert np.allclose([p @ right(d), p @ right(e)], D)
        PATH.append(V[v] + p)
ALT = ("A tree with nine points and eight edges. A thin closed path goes around the tree and runs along both sides of each "
       "edge. The edge at the upper right is dashed. It begins at a point of the rest of the tree, and the path goes up on "
       "one side of it and down on the other.")


@figure("n20-rcfb-continua", size=(FULL * 0.62, 2.35), alt=ALT)
def draw(c):
    for a, b in EDGES:
        c.segment(V[a], V[b], color="ink", width=1.3, dash="dashed" if (a, b) == LAST else "solid")
    for p in V.values():
        c.point(p, r=1.9)
    c.path(PATH, color="accent", width=0.8, closed=True)
    n = right(unit(0, 1))
    a, b = V[0] + 0.42 * (V[1] - V[0]) + D * n, V[0] + 0.62 * (V[1] - V[0]) + D * n
    c.arrow(a, b, color="accent", width=0.8)
    c.label(V[8], "y_k", pos="above", gap=6)
    c.label(V[3], "a_k", pos="right", gap=7)
