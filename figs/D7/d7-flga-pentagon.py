"""D7, Chapter 10, fig:flga-pentagon. The blow-up of the pentagon with parts of size 3, and the 14 triangle-free graphs on
five vertices.

The method: all graphs on five vertices without a triangle are listed up to isomorphism, and compared with the list of the
text. A graph occurs in a blow-up if some map of its vertices to the five parts gives exactly its edges.
"""

from itertools import combinations, product
from math import cos, pi, sin

from mhb.figlib import FULL, figure

from flagkit import graph, isomorphic, ring, triangle_free

LIST = ["", "01", "01 02", "01 23", "01 02 03", "01 02 13", "01 02 34", "01 02 03 04", "01 02 03 14", "01 02 13 23",
        "01 02 13 24", "01 02 03 14 24", "01 02 13 24 34", "01 02 03 14 24 34"]
EDGES = [[(int(e[0]), int(e[1])) for e in s.split()] for s in LIST]
PAIRS = list(combinations(range(5), 2))
CLASSES = []
for bits in product((0, 1), repeat=10):
    g = [e for e, b in zip(PAIRS, bits, strict=True) if b]
    if triangle_free(g) and not any(len(g) == len(h) and isomorphic(5, g, h) for h in CLASSES):
        CLASSES.append(g)
assert len(CLASSES) == 14 and all(any(isomorphic(5, g, h) for h in CLASSES) for g in EDGES)
assert not any(isomorphic(5, g, h) for g, h in combinations(EDGES, 2))
SEEN = {tuple(e for e in PAIRS if (w[e[0]] - w[e[1]]) % 5 in (1, 4)) for w in product(range(5), repeat=5)}
OCCURS = [tuple(g) in SEEN for g in EDGES]
assert [i + 1 for i, o in enumerate(OCCURS) if not o] == [4, 6, 7, 11]
ALT = ("Left: five groups of three vertices at the corners of a pentagon. Neighboring groups are joined by all nine edges. "
       "Right: fourteen small graphs on five vertices with the numbers 1 to 14, in three rows. The graphs 4, 6, 7 and 11 are drawn "
       "with empty circles, the other ten with filled circles.")


@figure("d7-flga-pentagon", size=(FULL, 2.45), panels=2, aspect="equal", share=False, ratios=(2.0, 3.0), alt=ALT)
def pentagon(a, b):
    parts = []
    for i in range(5):
        t = pi / 2 - 2 * pi * i / 5
        m = (2.0 * cos(t), 2.0 * sin(t))
        parts.append([(m[0] + 0.36 * j * -sin(t), m[1] + 0.36 * j * cos(t)) for j in (-1, 0, 1)])
    for i in range(5):
        for p, q in product(parts[i], parts[(i + 1) % 5]):
            a.segment(p, q, color="muted", width=0.5)
    for p in (p for part in parts for p in part):
        a.circle(p, 0.12, fill="accent", color="ink", width=0.7)
    pos = ring([0, 1, 3, 4, 2], 0.62)
    for i, g in enumerate(EDGES):
        x, y = 2.0 * (i % 5), -2.05 * (i // 5)
        graph(b, (x, y), pos, g, hollow=not OCCURS[i], r=0.12, width=0.9)
        b.label((x, y - 0.95), str(i + 1), pos="center", size="footnotesize", color="ink" if OCCURS[i] else "muted")
