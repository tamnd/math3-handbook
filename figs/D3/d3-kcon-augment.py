"""D3, Chapter 1, fig:kcon-augment. Augmenting paths in a directed graph: the second path reverses an arc of the first.

The arcs are s->a, s->c, a->b, a->d, c->b, b->t and d->t, each with capacity 1. The method: the program runs the
breadth-first search of alg:kcon-augment, with the arcs in this order. The first search finds s a b t. In the
residual graph the arcs of this path point backwards, and the second search finds s c b a d t, which uses the arc
from b to a. The two units of flow then lie on the paths s a d t and s c b t, and the program checks that no third
path exists.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import arc  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

ARCS = [("s", "a"), ("s", "c"), ("a", "b"), ("a", "d"), ("c", "b"), ("b", "t"), ("d", "t")]


def search(cap):
    """Breadth-first search in the residual graph cap; the path to t as a list of vertices, or None."""
    via, queue = {"s": None}, ["s"]
    while queue:
        u = queue.pop(0)
        for (x, y), k in cap.items():
            if x == u and k > 0 and y not in via:
                via[y] = u
                queue.append(y)
    if "t" not in via:
        return None
    path = ["t"]
    while via[path[-1]] is not None:
        path.append(via[path[-1]])
    return path[::-1]


CAP = {}
for u, v in ARCS:
    CAP[(u, v)], CAP[(v, u)] = 1, 0
P1 = search(CAP)
for i in range(1, len(P1)):
    CAP[(P1[i - 1], P1[i])] -= 1
    CAP[(P1[i], P1[i - 1])] += 1
RESIDUAL = sorted(k for k, v in CAP.items() if v > 0)
P2 = search(CAP)
for i in range(1, len(P2)):
    CAP[(P2[i - 1], P2[i])] -= 1
    CAP[(P2[i], P2[i - 1])] += 1
assert P1 == ["s", "a", "b", "t"] and P2 == ["s", "c", "b", "a", "d", "t"] and search(CAP) is None
FLOW = sorted(a for a in ARCS if CAP[a] == 0)
assert FLOW == sorted([("s", "a"), ("a", "d"), ("d", "t"), ("s", "c"), ("c", "b"), ("b", "t")])
POS = {"s": (0.0, 0.0), "a": (1.0, 0.6), "c": (1.0, -0.6), "d": (2.0, 0.6), "b": (2.0, -0.6), "t": (3.0, 0.0)}
LPOS = {"s": "left", "t": "right", "a": "above", "d": "above", "c": "below", "b": "below"}


def on(path):
    return {(path[i - 1], path[i]) for i in range(1, len(path))}


ALT = ("Three drawings of six dots s, a, c, d, b, t with arrows. Left: the arrows s to a, s to c, a to b, a to d, c "
       "to b, b to t and d to t, with the path s, a, b, t thick. Middle: the residual graph, where the arrows of "
       "that path point backwards; the path s, c, b, a, d, t is thick and uses the arrow from b back to a. Right: "
       "two thick paths, s, a, d, t and s, c, b, t, and the arrow a to b is now thin.")


def dots(c):
    for v, p in POS.items():
        c.point(p, v, pos=LPOS[v], r=2.0)


@figure("d3-kcon-augment", size=(FULL, 1.3), panels=3, alt=ALT)
def augment(a, b, c):
    for u, v in ARCS:
        hot = (u, v) in on(P1)
        arc(a, POS[u], POS[v], color="accent" if hot else "ink", width=style.CURVE + 0.3 if hot else style.VECTOR)
    dots(a)
    a.caption = "the first path"
    for u, v in RESIDUAL:
        hot = (u, v) in on(P2)
        bend = 0.12 if (v, u) in RESIDUAL else 0.0
        arc(b, POS[u], POS[v], color="accent" if hot else "ink", width=style.CURVE + 0.3 if hot else style.VECTOR,
            bend=bend)
    dots(b)
    b.caption = "the residual graph"
    for u, v in ARCS:
        hot = (u, v) in FLOW
        arc(c, POS[u], POS[v], color="accent" if hot else "muted", width=style.CURVE + 0.3 if hot else style.CTRL)
    dots(c)
    c.caption = "two disjoint paths"
