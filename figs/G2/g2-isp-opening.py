"""G2, Chapter 3, fig:isp-opening.

The five regular polyhedra, each with its Schläfli symbol {p, q}: p sides to a face, q faces at a vertex.

The method: the vertices are the exact coordinates of Section 3.3, scaled to the unit sphere; the faces are found
from the vertices (ispkit.faces). The program checks V, E, F, the face size p, the vertex degree q and V - E + F = 2.
"""

from mhb.figlib import figure
from ispkit import shade, solid

VIEW = (-15, 26)
SOLIDS = [("tetrahedron", 3, 3, 4, 6, 4), ("cube", 4, 3, 8, 12, 6), ("octahedron", 3, 4, 6, 12, 8),
          ("dodecahedron", 5, 3, 20, 30, 12), ("icosahedron", 3, 5, 12, 30, 20)]
DATA = {}
for name, p, q, v, e, f in SOLIDS:
    V, F, E = solid(name)
    assert (len(V), len(E), len(F)) == (v, e, f) and v - e + f == 2
    assert all(len(face) == p for face in F)
    assert all(sum(i in edge for edge in E) == q for i in range(len(V)))
    DATA[name] = (V, F, p, q)

ALT = ("The five regular polyhedra in a row, each drawn with its hidden edges dashed: the tetrahedron {3,3}, the "
       "cube {4,3}, the octahedron {3,4}, the dodecahedron {5,3} and the icosahedron {3,5}.")


@figure("g2-isp-opening", size=(5.35, 1.45), panels=5, view=VIEW, alt=ALT)
def opening(*cs):
    for c, (name, *_ ) in zip(cs, SOLIDS):
        V, F, p, q = DATA[name]
        shade(c, V, F, VIEW)
        c.text((0, 0, -1.08), name, pos="below")
        c.label((0, 0, -1.45), r"\{%d,%d\}" % (p, q), pos="below")
