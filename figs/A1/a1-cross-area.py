"""A1, Chapter 1, fig:cross-area.

u x v is perpendicular to u and v, and its length is the area of their parallelogram: here (0,0,3) and area 3.

The method: u x v = (0, 0, 3) is computed from the formula; its length is the area 3 of the parallelogram
on u = (2, 0, 0) and v = (1, 1.5, 0), base 2 times height 1.5.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, View, add, cross, right_angle  # noqa: E402

U, V = (2, 0, 0), (1, 1.5, 0)


def tikz() -> str:
    view = View(az=-55, el=32, scale=1.2)
    w = cross(U, V)
    assert w == (0, 0, 3.0)
    out = [view.axes((3.4, 2.6, 3.6))]
    out.append(view.poly([(0, 0, 0), U, add(U, V), V], "accent!50, fill=accent!14"))
    out.append(f"\\node[accent, font=\\small] at {view((1.5, 0.75, 0))} {{area $3$}};")
    out.append(f"\\draw[ink, {VEC}] {view((0, 0, 0))} -- {view(U)};")
    out.append(f"\\draw[ink, {VEC}] {view((0, 0, 0))} -- {view(V)};")
    out.append(f"\\node[ink, below] at {view(U)} {{$\\mathbf{{u}}$}};")
    out.append(f"\\node[ink, below right] at {view(V)} {{$\\mathbf{{v}}$}};")
    out.append(f"\\draw[accent, {VEC}] {view((0, 0, 0))} -- {view(w)};")
    out.append(f"\\node[accent, right] at {view(w)} {{$\\mathbf{{u}}\\times\\mathbf{{v}} = (0,0,3)$}};")
    out.append(right_angle((0, 0, 0), w, U, 0.25, view))
    return "\n".join(out)
