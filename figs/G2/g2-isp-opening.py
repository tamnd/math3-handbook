"""G2, Chapter 3, fig:isp-opening.

The five Platonic solids, each with its Schläfli symbol {p, q}: p sides to a face, q faces at a vertex.

The method: the vertices are the coordinates of Section 3.3 scaled to the unit sphere, and the faces are computed
from the vertices (solidkit.faces). solidkit checks V, E, F, the face size p, the vertex degree q, the equal edges
and V - E + F = 2 for each solid; here the symbols in the labels are taken from the same table.
"""

from mhb.figlib import figure
from solidkit import SCHLAFLI, shade, solid

VIEW = (-15, 26)
NAMES = ["tetrahedron", "cube", "octahedron", "dodecahedron", "icosahedron"]
assert [SCHLAFLI[n] for n in NAMES] == [(3, 3), (4, 3), (3, 4), (5, 3), (3, 5)]

ALT = ("The five Platonic solids in a row, each drawn with its hidden edges dashed and labelled with its Schläfli "
       "symbol: the tetrahedron {3,3}, the cube {4,3}, the octahedron {3,4}, the dodecahedron {5,3} and the "
       "icosahedron {3,5}.")


@figure("g2-isp-opening", size=(5.35, 1.45), panels=5, view=VIEW, share=True, alt=ALT)
def opening(*cs):
    for c, name in zip(cs, NAMES):
        V, F, _ = solid(name)
        shade(c, V, F, VIEW)
        c.text((0, 0, -1.08), name, pos="below")
        c.label((0, 0, -1.5), r"\{%d, %d\}" % SCHLAFLI[name], pos="below")
