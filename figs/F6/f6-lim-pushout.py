"""F6, Chapter 5, fig:lim-pushout. The wedge of two circles as a pushout of spaces.

A point maps to the base point of each of two circles; the pushout glues the two base points and gives the wedge
S^1 ∨ S^1, a figure eight. The program models each circle by a cycle graph with n vertices and n edges, and the
point by one vertex. It computes the pushout of the vertex sets by union-find, keeps all 2n edges, and checks for
n = 3, ..., 12 that there are 2n - 1 vertices, that the glued vertex has degree 4 and the others degree 2, and that
V - E = -1, the Euler characteristic of the figure eight.
"""

from mhb.figlib import FULL, figure

for n in range(3, 13):
    parent = list(range(2 * n))         # the vertices of the two cycles, 0..n-1 and n..2n-1

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    parent[find(0)] = find(n)           # the point goes to the base point 0 of each cycle
    edges = [(i, (i + 1) % n) for i in range(n)] + [(n + i, n + (i + 1) % n) for i in range(n)]
    V = {find(v) for v in range(2 * n)}
    deg = {v: 0 for v in V}
    for s, t in edges:
        deg[find(s)] += 1
        deg[find(t)] += 1
    assert len(V) == 2 * n - 1 and len(V) - len(edges) == -1
    assert sorted(deg.values()) == [2] * (2 * n - 2) + [4]

ALT = ("Four pictures at the corners of a square. Top left: one point. Top right and bottom left: a circle with a "
       "marked base point. Bottom right: two circles that touch at one marked point, a figure eight. Arrows go from "
       "the point to each circle and from each circle to the figure eight.")


@figure("f6-lim-pushout", size=(FULL, 2.2), alt=ALT)
def pushout(c):
    r = 0.38
    c.point((0.0, 1.6), color="accent", r=2.4)
    c.circle((2.6, 1.6), r, color="ink")
    c.point((2.6 - r, 1.6), color="accent", r=2.4)
    c.circle((0.0, 0.0), r, color="ink")
    c.point((0.0, r), color="accent", r=2.4)
    c.circle((2.6 - r, 0.0), r, color="ink")
    c.circle((2.6 + r, 0.0), r, color="ink")
    c.point((2.6, 0.0), color="accent", r=2.4)
    c.arrow((0.25, 1.6), (2.6 - r - 0.25, 1.6))
    c.arrow((0.0, 1.35), (0.0, r + 0.25))
    c.arrow((2.6, 1.6 - r - 0.15), (2.6, 0.55))
    c.arrow((r + 0.2, 0.0), (2.6 - 2 * r - 0.2, 0.0))
    c.label((2.6, 2.1), "S^1", pos="center", size="small")
    c.label((-0.75, 0.0), "S^1", pos="center", size="small")
    c.label((2.6, -0.6), r"S^1 \vee S^1", pos="center", size="small")
    c.label((-0.4, 1.6), r"\{\ast\}", pos="center", size="small")
