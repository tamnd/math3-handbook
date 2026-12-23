"""D7, Chapter 8, fig:ldim-weak-saturation. A weakly K_4-saturated graph with 6 vertices and 9 edges, and its steps.

The method: two vertices are joined when they differ by at most 2. The program checks that each step of the order 14, 25,
36, 15, 26, 16 completes a copy of K_4, and that no graph with 8 edges works.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from itertools import combinations  # noqa: E402

from ldimkit import outside, ring  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

EDGES = list(combinations(range(1, 7), 2))
START = [(i, j) for i, j in EDGES if j - i <= 2]
STEPS = [(1, 4), (2, 5), (3, 6), (1, 5), (2, 6), (1, 6)]
assert len(START) == 9 and sorted(START + STEPS) == EDGES


def allowed(g, e):
    common = [v for v in range(1, 7) if v not in e and all(tuple(sorted((v, x))) in g for x in e)]
    return any(q in g for q in combinations(common, 2))


now = set(START)
for step in STEPS:
    assert allowed(now, step)
    now.add(step)


def closes(g):
    g = set(g)
    while new := [e for e in EDGES if e not in g and allowed(g, e)]:
        g.update(new)
    return len(g) == 15


assert closes(START) and not any(closes(g) for g in combinations(EDGES, 8))
ALT = ("Two pictures of the vertices 1 to 6 on a circle. Left: the 9 edges between vertices whose numbers differ by at most 2. "
       "Right: these edges in gray, and the 6 other edges marked with the numbers 1 to 6: 14, 25, 36, 15, 26 and 16.")


@figure("d7-ldim-weak-saturation", size=(FULL, 2.45), panels=2, aspect="equal", alt=ALT)
def weak(a, b):
    at = ring(6, start=120)
    for i, j in START:
        a.segment(at[i], at[j], color="accent", width=1.3)
        b.segment(at[i], at[j], color="light", width=0.8)
    where = {(1, 4): 0.36, (2, 5): 0.36, (3, 6): 0.36, (1, 5): 0.5, (2, 6): 0.5, (1, 6): 0.5}
    for i, j in STEPS:
        b.segment(at[i], at[j], color="accent", width=1.3)
    for k, e in enumerate(STEPS):
        (x, y), (u, v) = at[e[0]], at[e[1]]
        s = where[e]
        p = (x + s * (u - x), y + s * (v - y))
        b.circle(p, 0.085, fill="white", color="white", width=0.2)
        b.label(p, str(k + 1), pos="center", size="footnotesize", color="accent")
    for c in (a, b):
        for i, p in at.items():
            c.point(p, r=2.1, color="ink")
            c.label(outside(p, 1.17), str(i), pos="center", size="footnotesize")
