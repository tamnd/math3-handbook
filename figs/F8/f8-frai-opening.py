"""F8, Chapter 9, fig:frai-opening. The first ten vertices of two graphs made with coins.

The coins come from Python's generator random.Random with the seeds 7 and 11, one coin for each pair of vertices. In
each graph the program looks for two disjoint sets U and V with two vertices each and a vertex outside them that is
joined to both vertices of U and to none of V, all among the first ten vertices. For the second graph it takes another
U. It checks the witness and that the two graphs differ.
"""

import itertools
import math
import random

from mhb.figlib import FULL, figure

N = 10


def coins(seed):
    rnd = random.Random(seed)
    return {(i, j) for i in range(N) for j in range(i + 1, N) if rnd.random() < 0.5}


def adj(edges, a, b):
    return (min(a, b), max(a, b)) in edges


def find(edges, avoid=()):
    """The first U, V and witness w in the order of the pairs, with U different from `avoid`."""
    for u in itertools.combinations(range(N), 2):
        if u == avoid:
            continue
        for v in itertools.combinations([x for x in range(N) if x not in u], 2):
            for w in range(N):
                if w in u or w in v:
                    continue
                if all(adj(edges, w, x) for x in u) and not any(adj(edges, w, x) for x in v):
                    return u, v, w
    return None


GRAPHS = []
for seed in (7, 11):
    e = coins(seed)
    u, v, w = find(e, GRAPHS[0][1] if GRAPHS else ())
    assert all(adj(e, w, x) for x in u) and not any(adj(e, w, x) for x in v) and w not in u + v
    assert not set(u) & set(v)
    GRAPHS.append((e, u, v, w))
assert GRAPHS[0][0] != GRAPHS[1][0]

ALT = ("Two graphs side by side, each with ten vertices on a circle and edges chosen by coin flips. In each graph two "
       "vertices are filled, two have a ring, and one is a square. The square vertex is joined to both filled vertices "
       "and to neither ringed vertex. The two graphs have different edges.")


@figure("f8-frai-opening", size=(FULL * 0.9, 2.3), panels=2, alt=ALT)
def opening(a, b):
    for c, (e, u, v, w) in zip((a, b), GRAPHS):
        at = {}
        for x in range(N):
            t = math.pi / 2 - 2 * math.pi * x / N
            at[x] = (math.cos(t), math.sin(t))
        for i, j in sorted(e):
            hot = w in (i, j) and (i in u or j in u)
            c.segment(at[i], at[j], color="accent" if hot else "muted", width=1.0 if hot else 0.5)
        for x in range(N):
            if x == w:
                p, s = at[x], 0.075
                c.polygon([(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)],
                          color="accent", fill="accent")
            elif x in u:
                c.point(at[x], r=2.6, color="accent")
            elif x in v:
                c.point(at[x], r=2.6, color="ink", hollow=True)
            else:
                c.point(at[x], r=1.6, color="ink")
