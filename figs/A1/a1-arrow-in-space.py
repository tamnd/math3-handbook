"""A1, Chapter 1, fig:arrow-in-space.

The vector a = (1, 2, 2) in R^3 as an arrow, with the box whose edges are its three entries.

The method: the box has edges 1, 2, 2 along the axes; the program checks that the length of a is 3.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, View  # noqa: E402

A = (1, 2, 2)
assert math.sqrt(sum(x * x for x in A)) == 3


def tikz() -> str:
    view = View(az=48, el=20, scale=1.25)
    x, y, z = A
    out = [view.axes((2.2, 3.0, 2.9))]
    box = "muted, dashed"
    for p, q in [((0, 0, 0), (x, 0, 0)), ((x, 0, 0), (x, y, 0)), ((x, y, 0), (0, y, 0)),
                 ((x, y, 0), (x, y, z)), ((0, 0, 0), (x, y, 0))]:
        out.append(f"\\draw[{box}] {view(p)} -- {view(q)};")
    out.append(f"\\draw[accent, {VEC}] {view((0, 0, 0))} -- {view(A)};")
    out.append(f"\\node[accent, above] at {view(A)} {{$\\mathbf{{a}} = (1,2,2)$}};")
    out.append(f"\\node[muted, below=1.5mm, font=\\small] at {view((x * 0.6, 0, 0))} {{$1$}};")
    out.append(f"\\node[muted, below right, font=\\small] at {view((x, y / 2, 0))} {{$2$}};")
    out.append(f"\\node[muted, right, font=\\small] at {view((x, y, z / 2))} {{$2$}};")
    out.append(f"\\node[ink, below left] at {view((0, 0, 0))} {{$O$}};")
    return "\n".join(out)
