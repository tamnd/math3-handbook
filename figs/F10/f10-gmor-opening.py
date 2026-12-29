"""F10, Chapter 7, fig:gmor-opening. A graph and what the two points of the topos of graphs see.

The graph X has the vertices a, b, c and the edges e1: a -> b, e2: b -> c, e3: a -> c and a loop e4: c -> c. The
vertex point sees X(V) = {a, b, c}, the edge point sees X(E) = {e1, e2, e3, e4}, and the source and target maps
X(E) -> X(V) are the transformations between the two points. The program lists all maps of graphs X -> X (pairs of
functions on vertices and edges that keep sources and targets) and checks for each one that the source and target
maps commute with it, that is, f_V(src e) = src(f_E e) and f_V(tgt e) = tgt(f_E e).
"""

import math
from itertools import product

from mhb.figlib import FULL, figure, tint

VERT = ["a", "b", "c"]
EDGE = {"e_1": ("a", "b"), "e_2": ("b", "c"), "e_3": ("a", "c"), "e_4": ("c", "c")}


def graph_maps():
    out = []
    for fv in product(VERT, repeat=len(VERT)):
        f_v = dict(zip(VERT, fv))
        for fe in product(EDGE, repeat=len(EDGE)):
            f_e = dict(zip(EDGE, fe))
            if all(EDGE[f_e[e]] == (f_v[EDGE[e][0]], f_v[EDGE[e][1]]) for e in EDGE):
                out.append((f_v, f_e))
    return out


MAPS = graph_maps()
assert len(MAPS) >= 2                                   # the identity and the constant map at the loop
for f_v, f_e in MAPS:
    for e, (s, t) in EDGE.items():
        assert f_v[s] == EDGE[f_e[e]][0] and f_v[t] == EDGE[f_e[e]][1]

ALT = ("Two panels. In the first, a graph with three dots a, b, c: arrows e 1 from a to b, e 2 from b to c, e 3 from "
       "a to c, and a loop e 4 at c. In the second, a box X of E that lists the four edges and a box X of V that "
       "lists the three vertices, with two arrows sigma and tau from the first box to the second.")

POS = {"a": (0.0, 0.0), "b": (1.0, 1.2), "c": (2.0, 0.0)}


def shrink(p, q, d=0.13):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return (p[0] + d * dx / n, p[1] + d * dy / n), (q[0] - d * dx / n, q[1] - d * dy / n)


@figure("f10-gmor-opening", size=(FULL * 0.9, 1.9), panels=2, share=False, ratios=(1.0, 1.3), alt=ALT)
def opening(a, b):
    a.view(-0.5, 2.9, -0.5, 1.6)
    for v, p in POS.items():
        a.point(p, label=v, pos={"a": "left", "b": "above", "c": "below"}[v], gap=4)
    for e, (s, t) in EDGE.items():
        if s == t:
            continue
        p, q = shrink(POS[s], POS[t])
        a.arrow(p, q, color="accent", label=e, pos={"e_1": "above left", "e_2": "above right",
                                                     "e_3": "below"}[e], at=0.5)
    a.arc((2.4, 0.0), 0.32, -155, 155, color="accent", arrow="->")
    a.label((2.72, 0.0), "e_4", pos="right", color="accent", size="footnotesize")
    a.caption = f"a graph $X$ ({len(MAPS)} maps $X \\to X$)"
    b.view(-0.2, 5.2, -0.3, 2.1)
    b.rounded_rect(0.0, 0.0, 1.4, 1.9, 0.2, color="ink", width=0.8, fill=tint("accent", 0.9))
    b.label((0.7, 2.0), "X(E)", pos="above")
    for i, e in enumerate(EDGE):
        b.label((0.7, 1.6 - 0.4 * i), e, pos="center", size="footnotesize")
    b.rounded_rect(3.6, 0.2, 5.0, 1.7, 0.2, color="ink", width=0.8, fill=tint("accent", 0.9))
    b.label((4.3, 1.8), "X(V)", pos="above")
    for i, v in enumerate(VERT):
        b.label((4.3, 1.4 - 0.45 * i), v, pos="center", size="footnotesize")
    b.arrow((1.55, 1.2), (3.45, 1.2), label="\\sigma_X", pos="above", at=0.5, color="accent")
    b.arrow((1.55, 0.7), (3.45, 0.7), label="\\tau_X", pos="below", at=0.5, color="accent")
    b.caption = "the edge point and the vertex point"
