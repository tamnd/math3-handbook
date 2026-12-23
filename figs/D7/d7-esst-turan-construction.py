"""D7, Chapter 2, fig:esst-turan-construction. The two types of edges of Turán's construction.

The method: three classes with three vertices each sit at the corners of a triangle, and the arrows go from each class
to the next one. The program builds the construction for n = 9, counts 27 edges of the first type and 27 of the second,
checks that no four vertices span four edges, and checks that the drawn triples are of the stated types.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

V = [(i, j) for i in range(3) for j in range(3)]


def kind(t):
    c = sorted(v[0] for v in t)
    if c == [0, 1, 2]:
        return 1
    for i in range(3):
        if c.count(i) == 2 and c.count((i + 1) % 3) == 1:
            return 2
    return 0


EDGES = {frozenset(t): kind(t) for t in combinations(V, 3) if kind(t)}
assert sorted(EDGES.values()) == [1] * 27 + [2] * 27
assert not any(all(frozenset(t) in EDGES for t in combinations(q, 3)) for q in combinations(V, 4))

R = 1.65
CENTER = [(R * math.cos(t), R * math.sin(t)) for t in (math.pi / 2, math.pi * 7 / 6, -math.pi / 6)]
P = {}
for i, (x, y) in enumerate(CENTER):
    t = math.atan2(y, x) + math.pi / 2
    for j in range(3):
        P[i, j] = (x + (j - 1) * 0.42 * math.cos(t), y + (j - 1) * 0.42 * math.sin(t))
ONE = [(0, 1), (1, 1), (2, 1)]
TWO = [(0, 1), (0, 2), (1, 0)]
NOT = [(1, 1), (1, 2), (0, 0)]
assert kind(ONE) == 1 and kind(TWO) == 2 and kind(NOT) == 0

ALT = ("Two panels with three round classes at the corners of a triangle, with three vertices each and arrows from "
       "each class to the next one outside the triangle. Left, a shaded triangle has one vertex in each class. Right, a "
       "shaded triangle has two vertices in the top class and one in the class at the lower left, which is next.")


@figure("d7-esst-turan-construction", size=(FULL, 2.6), panels=2, aspect="equal", alt=ALT)
def construction(a, b):
    for c, tri, cap in ((a, ONE, "the first type"), (b, TWO, "the second type")):
        for i, (x, y) in enumerate(CENTER):
            c.circle((x, y), 0.72, color="muted", width=0.7)
            c.label((x * 1.62, y * 1.62), f"V_{i}", pos="center", size="footnotesize")
            t0 = math.atan2(y, x)
            p, q = t0 + 0.62, t0 + 2 * math.pi / 3 - 0.62
            c.arrow((1.75 * math.cos(p), 1.75 * math.sin(p)), (1.75 * math.cos(q), 1.75 * math.sin(q)), color="muted",
                    width=0.9)
        c.region([P[v] for v in tri], color="accent")
        c.polygon([P[v] for v in tri], color="accent", width=1.3)
        for p in P.values():
            c.point(p, r=2.0)
        c.caption = cap
