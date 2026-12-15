"""S7, Chapter 3, fig:shp-family-tree. The family tree of four sided shapes (Section 5), with the inclusive meanings
of the chapter. An arrow goes from a family to a smaller family inside it: quadrilateral to trapezoid and kite,
trapezoid to parallelogram, parallelogram to rectangle and rhombus, kite to rhombus, rectangle and rhombus to square.

Method: the shapes and their marks come from QUADS in s7_shp.py; asserts check the marks, and that each arrow goes from
left to right, so the tree reads from the most general shape on the left to the square on the right.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import LIGHT, LINE, QUADS, check_marks, kid, marked, shift  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

S = 0.8
NODES = {"quadrilateral": (0.9, 2.4), "trapezoid": (4.1, 3.7), "kite": (4.1, 0.9), "parallelogram": (7.3, 3.7),
         "rectangle": (10.5, 3.7), "rhombus": (10.5, 1.2), "square": (13.5, 2.45)}
EDGES = [("quadrilateral", "trapezoid"), ("quadrilateral", "kite"), ("trapezoid", "parallelogram"),
         ("parallelogram", "rectangle"), ("parallelogram", "rhombus"), ("kite", "rhombus"),
         ("rectangle", "square"), ("rhombus", "square")]
ANY = [(0.0, 0.0), (1.5, 0.2), (1.25, 1.05), (0.25, 0.85)]
for n in QUADS:
    check_marks(n)
for p, q in EDGES:
    assert NODES[q][0] - NODES[p][0] > 2.0


def size(pts):
    return max(x for x, _ in pts), max(y for _, y in pts)


@figure("s7-shp-family-tree", size=(FULL, 1.9), alt="A family tree of seven four sided shapes, each drawn with its marks and its name. Arrows go from quadrilateral to trapezoid and to kite, from trapezoid to parallelogram, from parallelogram to rectangle and to rhombus, from kite to rhombus, and from rectangle and from rhombus to square.")
def shp_family_tree(c):
    kid(c, "normalsize")
    for p, q in EDGES:
        (x1, y1), (x2, y2) = NODES[p], NODES[q]
        c.path([(x1 + 1.0, y1 + 0.15), (x2 - 1.0, y2 + 0.15)], color="accent", width=0.7, arrow="->")
    for name, (x, y) in NODES.items():
        pts0 = ANY if name == "quadrilateral" else QUADS[name][0]
        w, h = size(pts0)
        dx, dy = x - S * w / 2, y + 0.25 - S * h / 2
        if name == "quadrilateral":
            c.polygon(shift(ANY, dx, dy, S), fill=LIGHT, color="ink", width=LINE)
        else:
            marked(c, name, dx, dy, S)
        c.text((x, y - 0.75), name, size="normalsize")
