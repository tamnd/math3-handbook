"""G3, Chapter 10, fig:ggb-refinement.

The three moves of thm:ggb-refinement, drawn in the plane. Left: a new vertex p inside a triangle, joined to its
three vertices. Middle: a new vertex p inside an edge between two triangles, joined to the two opposite vertices.
Right: a new vertex p inside an edge on the boundary of the region (the thick line), joined to the opposite vertex.
The new edges and the new vertex are in the accent colour. Under each panel: the changes of V, E and F.

The method: the program stores each picture as lists of vertices, edges and triangles before and after the move,
and checks the changes (1, 3, 2), (1, 3, 2) and (1, 2, 1), so that V - E + F does not change.
"""

from mhb.figlib import FULL, figure

A, B, C, D = (0.0, 0.0), (2.0, 0.0), (0.9, 1.6), (1.1, -1.5)


def counts(vs, es, fs):
    return len(vs), len(es), len(fs)


MOVES = []
# move 1: p inside the triangle ABC
p1 = (0.95, 0.55)
before = (["A", "B", "C"], ["AB", "BC", "CA"], ["ABC"])
after = (["A", "B", "C", "p"], ["AB", "BC", "CA", "pA", "pB", "pC"], ["pAB", "pBC", "pCA"])
MOVES.append((before, after))
# move 2: p inside the edge AB between ABC and ABD
p2 = (1.0, 0.0)
before = (["A", "B", "C", "D"], ["AB", "BC", "CA", "AD", "BD"], ["ABC", "ABD"])
after = (["A", "B", "C", "D", "p"], ["Ap", "pB", "BC", "CA", "AD", "BD", "pC", "pD"], ["ApC", "pBC", "ApD", "pBD"])
MOVES.append((before, after))
# move 3: p inside the boundary edge AB of the triangle ABC
before = (["A", "B", "C"], ["AB", "BC", "CA"], ["ABC"])
after = (["A", "B", "C", "p"], ["Ap", "pB", "BC", "CA", "pC"], ["ApC", "pBC"])
MOVES.append((before, after))
CHANGES = []
for before, after in MOVES:
    v0, e0, f0 = counts(*before)
    v1, e1, f1 = counts(*after)
    CHANGES.append((v1 - v0, e1 - e0, f1 - f0))
    assert (v1 - v0) - (e1 - e0) + (f1 - f0) == 0
assert CHANGES == [(1, 3, 2), (1, 3, 2), (1, 2, 1)]
ALT = ("Three small drawings. Left: a triangle with a new point inside, joined to the three corners. Middle: two "
       "triangles that share a side, with a new point in the middle of that side, joined to the two far corners. "
       "Right: a triangle whose lower side is thick, the boundary, with a new point on it joined to the top corner. "
       "Under them: Delta V = 1, Delta E = 3, Delta F = 2 twice, and Delta V = 1, Delta E = 2, Delta F = 1.")


def tri(ax, *pts, boundary=None):
    ax.region(list(pts), color="accent", k=0.85)
    ax.path(list(pts), color="ink", width=0.7, closed=True)
    if boundary:
        ax.path(boundary, color="ink", width=2.0)


def text(ax, change):
    dv, de, df = change
    ax.label((1.0, -1.95), rf"\Delta V = {dv},\ \Delta E = {de},\ \Delta F = {df}", pos="center",
             size="footnotesize")


@figure("g3-ggb-refinement", size=(FULL, 2.0), panels=3, alt=ALT)
def refinement(a, b, c):
    tri(a, A, B, C)
    for q in (A, B, C):
        a.segment(p1, q, color="accent", width=0.9)
    a.point(p1, label=r"\mathbf{p}", pos="below", color="accent")
    text(a, CHANGES[0])

    tri(b, A, B, C)
    tri(b, A, B, D)
    for q in (C, D):
        b.segment(p2, q, color="accent", width=0.9)
    b.point(p2, label=r"\mathbf{p}", pos="above left", color="accent")
    text(b, CHANGES[1])

    tri(c, A, B, C, boundary=[A, B])
    c.segment(p2, C, color="accent", width=0.9)
    c.point(p2, label=r"\mathbf{p}", pos="below", color="accent")
    text(c, CHANGES[2])
