"""A1, Chapter 1, fig:vector-sum-parallelogram.

The sum of two arrows in three steps: u then v, v then u, and the parallelogram with the diagonal u + v.

The method: the sum is computed entry by entry, S = U + V = (3, 4), and each route is drawn head to tail from
the computed points; the check is that both routes end at S.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import CONSTR, TINT, VEC, add, grid, panel_label, pt  # noqa: E402

U, V = (2, 1), (1, 3)
S = add(U, V)
assert S == (3, 4) and add(V, U) == S


def panel(dx: float, step: int) -> str:
    out = [f"\\begin{{scope}}[xshift={dx}cm]", grid(0, 4, 0, 5)]
    if step == 2:
        out.append(f"\\fill[{TINT}] (0,0) -- {pt(U)} -- {pt(S)} -- {pt(V)} -- cycle;")
    first, second = (U, V) if step != 1 else (V, U)
    if step == 2:
        out.append(f"\\draw[{CONSTR}, dashed] {pt(U)} -- {pt(S)} -- {pt(V)};")
        out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(U)};")
        out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(V)};")
        out.append(f"\\node[ink, below right] at {pt((1.1, 0.5))} {{$\\mathbf{{u}}$}};")
        out.append(f"\\node[ink, left] at {pt((0.5, 1.6))} {{$\\mathbf{{v}}$}};")
        out.append(f"\\draw[accent, {VEC}] (0,0) -- {pt(S)};")
        out.append(f"\\node[accent, right] at {pt((1.55, 2.0))} {{$\\mathbf{{u}}+\\mathbf{{v}}$}};")
    else:
        names = ("u", "v") if step == 0 else ("v", "u")
        out.append(f"\\draw[ink, {VEC}] (0,0) -- {pt(first)};")
        out.append(f"\\draw[ink, {VEC}] {pt(first)} -- {pt(S)};")
        a = "below right" if step == 0 else "left"
        b = "right" if step == 0 else "above left"
        out.append(f"\\node[ink, {a}] at {pt((first[0] / 2, first[1] / 2))} {{$\\mathbf{{{names[0]}}}$}};")
        out.append(f"\\node[ink, {b}] at {pt(add(first, (second[0] / 2, second[1] / 2)))} "
                   f"{{$\\mathbf{{{names[1]}}}$}};")
    out.append(f"\\fill[accent] {pt(S)} circle (1.6pt) node[above right, ink] {{$(3,4)$}};")
    out.append("\\node[muted, below left] at (0,0) {$O$};")
    words = ["(a) $\\mathbf{u}$, then $\\mathbf{v}$", "(b) $\\mathbf{v}$, then $\\mathbf{u}$",
             "(c) the diagonal"][step]
    out.append(panel_label(words, (2, -0.45)))
    out.append("\\end{scope}")
    return "\n".join(out)


def tikz() -> str:
    return "\n".join(panel(5.6 * k, k) for k in range(3))
