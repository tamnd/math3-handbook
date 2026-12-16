"""G1, Chapter 4, fig:tcon-cut-points. Four spaces made of arcs, with the components left when a point is removed.

Each space is a graph: a set of vertices and a list of edges, each edge an arc. Removing a vertex v of degree d leaves
as many components as there are pieces of the graph once v is cut out; removing an inner point of an edge cuts the
edge. The program computes these numbers with a union-find on the graph with the removed point split, and checks the
values printed in the figure: (a) the segment, 1 at the ends and 2 inside; (b) the letter Y, 3 at the centre, 1 at
the ends, 2 inside an arm; (c) the figure eight, 2 at the crossing and 1 elsewhere; (d) the theta curve, 1 everywhere.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def components(vertices, edges, cut):
    """Components of the graph minus a point: cut = ("v", v) or ("e", i) for an inner point of edge i."""
    nodes = [v for v in vertices if cut != ("v", v)]
    pieces = []                            # each edge becomes one or two pieces, joined to their end vertices
    for i, (u, w) in enumerate(edges):
        if cut == ("e", i):
            pieces += [(u, None), (w, None)]
        else:
            pieces.append((u, w))
    parent = {x: x for x in nodes}
    parent.update({("p", k): ("p", k) for k in range(len(pieces))})

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for k, ends in enumerate(pieces):
        for e in ends:
            if e is not None and e in parent:
                parent[find(e)] = find(("p", k))
    return len({find(x) for x in parent})


GRAPHS = {
    "segment": (["a", "b"], [("a", "b")]),
    "Y": (["o", "1", "2", "3"], [("o", "1"), ("o", "2"), ("o", "3")]),
    "eight": (["o"], [("o", "o"), ("o", "o")]),
    "theta": (["u", "w"], [("u", "w"), ("u", "w"), ("u", "w")]),
}
assert components(*GRAPHS["segment"], ("v", "a")) == 1 and components(*GRAPHS["segment"], ("e", 0)) == 2
assert components(*GRAPHS["Y"], ("v", "o")) == 3 and components(*GRAPHS["Y"], ("v", "1")) == 1
assert components(*GRAPHS["Y"], ("e", 0)) == 2
assert components(*GRAPHS["eight"], ("v", "o")) == 2 and components(*GRAPHS["eight"], ("e", 0)) == 1
assert all(components(*GRAPHS["theta"], cut) == 1 for cut in (("v", "u"), ("v", "w"), ("e", 0), ("e", 2)))
ALT = ("Four panels. (a) A horizontal segment, with 1 written at each end and 2 at a point inside. (b) The letter Y, "
       "three arms meeting at a point marked 3, with 1 at each free end. (c) A figure eight, two loops meeting at a "
       "point marked 2. (d) A theta curve, a circle with a horizontal diameter; its two vertices are dots with no "
       "number.")


def mark(c, p, k, pos):
    c.point(p, r=1.8, color="accent")
    c.label(p, str(k), pos=pos, size="footnotesize", color="accent", gap=4)


@figure("g1-tcon-cut-points", size=(FULL, 1.5), panels=4, alt=ALT)
def cut_points(a, b, c, d):
    for cv in (a, b, c, d):
        cv.view(-1.15, 1.15, -1.0, 1.0)
    a.segment((-0.9, 0), (0.9, 0), color="ink", width=1.2)
    mark(a, (-0.9, 0), 1, "below")
    mark(a, (0.9, 0), 1, "below")
    mark(a, (0.2, 0), 2, "below")
    o = (0.0, 0.0)
    ends = [(0.0, -0.85), (-0.7, 0.7), (0.7, 0.7)]
    for e in ends:
        b.segment(o, e, color="ink", width=1.2)
        mark(b, e, 1, "right" if e[0] >= 0 else "left")
    mark(b, o, 3, "right")
    for s in (-1, 1):
        c.circle((0.48 * s, 0), 0.48, color="ink", width=1.2)
    c.point(o, r=1.8, color="accent")
    c.label((0, 0.66), "2", pos="center", size="footnotesize", color="accent")
    d.circle(o, 0.8, color="ink", width=1.2)
    d.segment((-0.8, 0), (0.8, 0), color="ink", width=1.2)
    d.point((-0.8, 0), r=1.8)
    d.point((0.8, 0), r=1.8)
