"""C7, Chapter 3, fig:spst-cut-gap. The cycle with six vertices: the value 1/2 on each edge, and a spanning tree.

The program checks for all 31 pairs of a set and its complement that the edges between them have the sum at least 1
if each edge has the value 1/2. The value is 3, and a spanning tree has 5 edges."""

import math

from mhb.figlib import FULL, figure

N = 6
EDGES = [(i, (i + 1) % N) for i in range(N)]
count = 0
for s in range(1, 2 ** (N - 1)):
    crossing = sum((s >> u & 1) != (s >> v & 1) for u, v in EDGES)
    assert crossing >= 2
    count += 1
assert count == 31 and N / 2 == 3 and N - 1 == 5
P = [(math.cos(math.radians(90 + 60 * i)), math.sin(math.radians(90 + 60 * i))) for i in range(N)]

ALT = ("Two hexagons with six vertices. (a) Each edge has the label 1/2, and a horizontal dashed line separates "
       "the three upper vertices from the three lower vertices and crosses two edges. (b) Five edges are thick with the label 1, and the "
       "edge at the lower right is thin and dotted with the label 0.")


def labels(c, value):
    for i, (u, v) in enumerate(EDGES):
        m = ((P[u][0] + P[v][0]) / 2, (P[u][1] + P[v][1]) / 2)
        c.label((1.2 * m[0], 1.2 * m[1]), value(i), pos="center", size="footnotesize")
    for p in P:
        c.point(p, r=2.0)


@figure("c7-spst-cut-gap", size=(FULL, 1.9), panels=2, alt=ALT)
def gap(a, b):
    for u, v in EDGES:
        a.segment(P[u], P[v], color="accent", width=1.0)
    a.segment((-1.4, 0.3), (1.4, 0.3), color="ink", width=0.8, dash="dashed")
    labels(a, lambda i: "1/2")
    a.caption = "cut relaxation: value 3"
    for i, (u, v) in enumerate(EDGES):
        b.segment(P[u], P[v], color="ink" if i == 3 else "accent", width=0.7 if i == 3 else 1.8,
                  dash="dotted" if i == 3 else "solid")
    labels(b, lambda i: "0" if i == 3 else "1")
    b.caption = "spanning tree: cost 5"
