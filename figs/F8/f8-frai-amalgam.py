"""F8, Chapter 9, fig:frai-amalgam. The free amalgam of a triangle abc and a path abd over the edge ab.

The program forms the free amalgam as the union of the two edge sets. It checks that the union contains both graphs
as induced subgraphs, that both restrict to the edge ab on {a, b}, and that c and d are not joined.
"""

from mhb.figlib import FULL, figure

A = {("a", "b")}
B = {("a", "b"), ("a", "c"), ("b", "c")}      # the triangle abc
C = {("a", "b"), ("b", "d")}                  # the path abd
AMALGAM = B | C


def induced(edges, vs):
    return {e for e in edges if set(e) <= vs}


assert induced(B, {"a", "b"}) == A == induced(C, {"a", "b"})
assert induced(AMALGAM, {"a", "b", "c"}) == B and induced(AMALGAM, {"a", "b", "d"}) == C
assert ("c", "d") not in AMALGAM and ("d", "c") not in AMALGAM and len(AMALGAM) == 4

ALT = ("Left: an edge ab in the middle, a triangle abc above it and a path abd below it, with arrows from the edge to "
       "both graphs. Right: the amalgam with the four vertices a, b, c, d, the edges ab, ac, bc and bd, and no edge "
       "between c and d.")


@figure("f8-frai-amalgam", size=(FULL * 0.9, 2.2), alt=ALT)
def amalgam(c):
    def graph(ox, oy, pos, edges, labels=True):
        for x, y in sorted(edges):
            c.segment((ox + pos[x][0], oy + pos[x][1]), (ox + pos[y][0], oy + pos[y][1]), color="ink", width=0.8)
        for v, p in pos.items():
            c.point((ox + p[0], oy + p[1]), r=2.2, color="accent" if v in "ab" else "ink")
            c.label((ox + p[0], oy + p[1]), v, pos=LAB[v], size="small", gap=3)

    LAB = {"a": "left", "b": "right", "c": "above", "d": "below"}
    ab = {"a": (0, 0), "b": (1, 0)}
    graph(0, 0, ab, A)
    graph(2.2, 1.0, {**ab, "c": (0.5, 0.7)}, B)
    graph(2.2, -1.0, {**ab, "d": (0.5, -0.7)}, C)
    c.arrow((1.3, 0.15), (1.9, 0.7), color="muted", width=0.6)
    c.arrow((1.3, -0.15), (1.9, -0.7), color="muted", width=0.6)
    c.arrow((3.6, 1.0), (4.6, 0.25), color="muted", width=0.6)
    c.arrow((3.6, -1.0), (4.6, -0.25), color="muted", width=0.6)
    graph(5.0, 0, {**ab, "c": (0.5, 0.75), "d": (0.5, -0.75)}, AMALGAM)
