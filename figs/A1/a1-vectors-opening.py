"""A1, Chapter 1, fig:vectors-opening.

Opening figure of A1, Chapter 1: one vector as an arrow on the grid and as a column of numbers.

The method: the arrow from the origin to (3, 2) and its copies at other starts all end at start + V;
the program checks that each copy fits in the grid.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import VEC, add, column, grid, pt  # noqa: E402

V = (3, 2)


def tikz() -> str:
    out = [grid(0, 8, 0, 4)]
    # the legs of the arrow: 3 units east, then 2 units north
    out.append(f"\\draw[accent, dashed] (0,0) -- {pt((V[0], 0))} -- {pt(V)};")
    out.append(f"\\node[accent, below] at {pt((V[0] / 2, 0))} {{$3$}};")
    out.append(f"\\node[accent, right] at {pt((V[0], V[1] / 2))} {{$2$}};")
    # copies of the same vector at other starting points
    for start in [(4, 0), (1, 2), (5, 2)]:
        end = add(start, V)
        if end[0] <= 8 and end[1] <= 4:
            out.append(f"\\draw[muted, {VEC}] {pt(start)} -- {pt(end)};")
    out.append(f"\\draw[accent, {VEC}] (0,0) -- {pt(V)};")
    out.append(f"\\fill[ink] (0,0) circle (1.5pt) node[below left] {{$O$}};")
    out.append(f"\\fill[ink] {pt(V)} circle (1.5pt) node[above left] {{$(3,2)$}};")
    out.append(f"\\node[accent, above left] at {pt((1.5, 1.0))} {{$\\mathbf{{v}}$}};")
    out.append(column([3, 2], (10.2, 2.0), name="\\mathbf{v}", scale=1.25))
    out.append("\\node[muted, font=\\small, align=center] at (10.2,0.6) {3 east\\\\2 north};")
    return "\n".join(out)
