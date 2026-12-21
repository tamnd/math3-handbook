"""D4, Chapter 4, fig:gnp-rado. The extension property of the Rado graph.

Panel (a) is a scheme: finite disjoint sets U and W of vertices and a vertex z outside them, joined to every vertex of
U and to no vertex of W. Panel (b) is the graph of Rado on 0, ..., 7, where i < j are joined when bit i of j is 1. The
program builds it, checks that it has 12 edges, and checks that z = 3 is joined to both vertices of U = {0, 1} and not
to the vertex of W = {2}, and that 3 is the least such vertex outside U and W.
"""

import math

from mhb.figlib import FULL, figure, style


def adjacent(i, j):
    i, j = min(i, j), max(i, j)
    return (j >> i) & 1 == 1


V = range(8)
EDGES = [(i, j) for j in V for i in range(j) if adjacent(i, j)]
U, W = (0, 1), (2,)
Z = min(z for z in V if z not in U + W and all(adjacent(z, u) for u in U) and not any(adjacent(z, w) for w in W))
assert len(EDGES) == 12 and Z == 3

POS = {v: (math.cos(math.pi / 2 + 2 * math.pi * v / 8), math.sin(math.pi / 2 + 2 * math.pi * v / 8)) for v in V}
SU = [(-1.6, -0.6), (-1.0, -0.9), (-1.4, -1.3)]
SW = [(1.0, -0.8), (1.6, -0.6), (1.3, -1.3)]
SZ = (0, 0.9)

ALT = ("(a) A vertex z at the top. On the lower left an oval U holds three vertices, and z is joined to each by a "
       "solid edge. On the lower right an oval W holds three vertices, and dotted lines from z to them mark pairs "
       "that are not edges. (b) Eight vertices 0 to 7 on a circle with the 12 edges of the graph of Rado. The "
       "vertices 0 and 1 form U, the vertex 2 forms W, and the vertex 3 is joined to 0 and 1 and not to 2; these "
       "edges are drawn thicker.")


@figure("d4-gnp-rado", size=(FULL, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def rado(a, b):
    a.circle((-1.33, -0.93), 0.62, color="muted", width=style.CTRL)
    a.circle((1.3, -0.9), 0.62, color="muted", width=style.CTRL)
    for q in SU:
        a.segment(SZ, q, color="series1", width=style.VECTOR)
    for q in SW:
        a.segment(SZ, q, color="muted", dash="dotted", width=style.CTRL)
    for q in SU + SW:
        a.point(q, r=1.8, color="ink")
    a.point(SZ, "z", pos="above", r=2.2, color="series1")
    a.label((-1.33, -1.75), "U", pos="below")
    a.label((1.3, -1.75), "W", pos="below")
    a.caption = r"$z$ sees all of $U$ and none of $W$"
    for i, j in EDGES:
        hot = Z in (i, j) and ({i, j} - {Z}) <= set(U)
        b.segment(POS[i], POS[j], color="series1" if hot else "muted",
                  width=style.CURVE if hot else style.CTRL)
    for v in V:
        col = "series1" if v == Z else "series2" if v in U else "series3" if v in W else "ink"
        b.point(POS[v], str(v), pos="auto", r=2.0, color=col)
    b.caption = r"$U = \{0, 1\}$, $W = \{2\}$, $z = 3$"
