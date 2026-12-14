"""A1, Chapter 1, fig:triple-product.

The box on u, v, w has volume |u . (v x w)|: base area times height, here 6 times 2 = 12.

The method: the program computes v x w and u . (v x w) = 12, the base area |u x v| = 6 and the height of w
over the base, (u x v) . w / |u x v| = 2, and checks 6 * 2 = 12. In the view it finds the corner farthest from
the eye and draws the three edges at that corner dotted.
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import HIDDEN, TINT, VEC, View, add, cross, dot, mul, norm  # noqa: E402

U, V, W = (2, 0, 0), (1, 3, 0), (1, 1, 2)


def tikz() -> str:
    view = View(az=-130, el=24, scale=1.35)
    assert cross(V, W) == (6, -2, -2) and dot(U, cross(V, W)) == 12
    assert norm(cross(U, V)) == 6 and dot(cross(U, V), W) / norm(cross(U, V)) == 2
    o = (0, 0, 0)
    corner = {}
    for a, b, c in itertools.product((0, 1), repeat=3):
        corner[(a, b, c)] = add(mul(a, U), mul(b, V), mul(c, W))
    hidden = min(corner, key=lambda k: view.depth(corner[k]))      # the corner farthest from the eye
    assert sum(hidden) >= 2          # the hidden corner is not the tip of one of the three vectors
    base = [corner[k] for k in [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]]
    out = [view.poly(base, f"accent!50, fill={TINT}")]
    for k in corner:                       # the twelve edges: corners that differ in one place
        for j in range(3):
            if k[j] == 0:
                m = tuple(1 if i == j else k[i] for i in range(3))
                if 0 in (sum(k), ) and j < 3 and m in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
                    continue               # the three edges at o are the vectors, drawn last
                style = f"muted, {HIDDEN}" if hidden in (k, m) else "ink!70, line width=0.4pt"
                out.append(f"\\draw[{style}] {view(corner[k])} -- {view(corner[m])};")
    foot = (W[0], W[1], 0)
    out.append(f"\\draw[accent, densely dashed] {view(W)} -- {view(foot)};")
    out.append(f"\\node[accent, right, font=\\small] at {view((W[0], W[1], 1))} {{$2$}};")
    for v, name, where in [(U, "u", "below"), (V, "v", "right"), (W, "w", "left")]:
        out.append(f"\\draw[ink, {VEC}] {view(o)} -- {view(v)};")
        out.append(f"\\node[ink, {where}] at {view(v)} {{$\\mathbf{{{name}}}$}};")
    out.append(f"\\node[accent, font=\\small] at {view((2.3, 1.2, 0))} {{$6$}};")
    return "\n".join(out)
