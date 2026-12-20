"""F6, Chapter 11, fig:kan-yoneda-extension. The extension along the Yoneda embedding, for the category with two morphisms s, t : 0 → 1.

(a) A presheaf P on this category is a directed graph, with the vertices P(0), the edges P(1), and the maps P(s) and
P(t) that give the source and the target of each edge. The triangle has 3 vertices and 3 edges. (b) The functor F sends
0 to a point, 1 to the interval [0, 1], and s and t to its two ends. Then Lan_y F glues one interval for each edge to
the points of its two vertices, and it sends the triangle to a circle. The program builds the category of elements of
the triangle, with 6 objects and 6 morphisms that are not identities. It checks that the glued space is connected, with
Euler characteristic 0 and two ends at each point.
"""

import math

from mhb.figlib import FULL, figure

from _f6 import Diagram


def realize(vertices, edges):
    """Lan_y F of the graph: the points and the open intervals of the glued space, after the ends of each interval
    are glued to the points of el(P) along the morphisms s and t. edges maps each edge to (source, target)."""
    el_obj = [(0, v) for v in vertices] + [(1, e) for e in edges]
    el_mor = [(m, (0, st[k]), (1, e)) for e, st in edges.items() for k, m in enumerate("st")]
    parent = {("pt", v): ("pt", v) for v in vertices}
    parent.update({(e, end): (e, end) for e in edges for end in (0, 1)})   # the two ends of the interval F(1)

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    for m, (_, v), (_, e) in el_mor:                           # F(s) is the end 0, F(t) is the end 1
        parent[find((e, 0 if m == "s" else 1))] = find(("pt", v))
    points = {find(x) for x in parent}
    ends = {p: sum(1 for e in edges for end in (0, 1) if find((e, end)) == p) for p in points}
    comp = {p: p for p in points}                              # connectedness: the intervals join their two ends

    def root(p):
        while comp[p] != p:
            p = comp[p]
        return p
    for e in edges:
        comp[root(find((e, 0)))] = root(find((e, 1)))
    return el_obj, el_mor, points, ends, len({root(p) for p in points})


TRI_V = ["p", "q", "r"]
TRI_E = {"e_1": ("p", "q"), "e_2": ("q", "r"), "e_3": ("r", "p")}
el_obj, el_mor, points, ends, components = realize(TRI_V, TRI_E)
assert len(el_obj) == 6 and len(el_mor) == 6
assert len(points) == 3 and len(TRI_E) == 3 and len(points) - len(TRI_E) == 0     # χ = 0
assert components == 1 and all(n == 2 for n in ends.values())                   # a connected 2-regular graph: a circle
# y(1): the edge 1_1 with the vertices s and t, which are different
_, _, points1, ends1, comp1 = realize(["s", "t"], {"1_1": ("s", "t")})
assert len(points1) == 2 and comp1 == 1 and sorted(ends1.values()) == [1, 1]     # the interval [0, 1]
_, _, points0, _, _ = realize(["1_0"], {})
assert len(points0) == 1                                                        # y(0) gives a point

ALT = ("Left: a directed triangle with the vertices p, q and r and the edges e 1 from p to q, e 2 from q to r and e 3 "
       "from r to p. Right: a circle with three dots p, q and r on it, and the three arcs between them labelled e 1, "
       "e 2 and e 3.")

ANGLE = {"p": 210.0, "q": 330.0, "r": 90.0}


@figure("f6-kan-yoneda-extension", size=(FULL, 2.0), panels=2, alt=ALT)
def extension_fig(a, b):
    d = Diagram(a, size="small", label_size="scriptsize")
    for v, ang in ANGLE.items():
        d.obj(v, (0.8 * math.cos(math.radians(ang)), 0.8 * math.sin(math.radians(ang))), v, dot=True)
    for e, (s, t) in TRI_E.items():
        d.arr(s, t, e, side="right", color="accent")
    a.caption = r"the graph $P$"
    b.circle((0.0, 0.0), 0.8, color="accent")
    for v, ang in ANGLE.items():
        p = (0.8 * math.cos(math.radians(ang)), 0.8 * math.sin(math.radians(ang)))
        b.point(p, v, pos=ang, size="small")
    for e, (s, t) in TRI_E.items():
        mid = (ANGLE[s] + ((ANGLE[t] - ANGLE[s]) % 360.0) / 2) % 360.0
        p = (1.05 * math.cos(math.radians(mid)), 1.05 * math.sin(math.radians(mid)))
        b.label(p, e, pos="center", size="scriptsize", color="accent")
    b.caption = r"$(\operatorname{Lan}_{\mathsf{y}} F)(P)$, a circle"
