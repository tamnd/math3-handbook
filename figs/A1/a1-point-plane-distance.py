"""A1, Chapter 1, fig:point-plane-distance.

The distance from q = (1,1,1) to the plane 2x + 3y + 6z = 6 is 5/7, measured along the normal.

The method: the foot is f = q - ((n . q - 6) / |n|^2) n = (39/49, 34/49, 19/49); the program checks that f
lies on the plane, and the distance |n . q - 6| / |n| is 5/7.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _space import CURVE, VEC, View, add, dot, mul, right_angle, sub  # noqa: E402

P, Q, R = (3, 0, 0), (0, 2, 0), (0, 0, 1)
N = (2, 3, 6)
X = (1, 1, 1)


def tikz() -> str:
    view = View(az=35, el=14, scale=1.6)
    t = (dot(N, X) - 6) / dot(N, N)          # 5/49
    foot = sub(X, mul(t, N))                 # (39/49, 34/49, 19/49)
    assert abs(foot[0] - 39 / 49) < 1e-12 and abs(dot(N, foot) - 6) < 1e-12
    out = [view.axes((3.9, 2.6, 2.0))]
    out.append(view.poly([P, Q, R], "accent!50, fill=accent!12, fill opacity=0.85"))
    out.append(f"\\draw[ink, {VEC}] {view(P)} -- {view(X)};")
    out.append(f"\\node[ink, below, font=\\small] at {view(add(P, mul(0.45, sub(X, P))))} "
               f"{{$\\mathbf{{q}} - \\mathbf{{p}}$}};")
    out.append(f"\\draw[accent, {CURVE}] {view(foot)} -- {view(X)};")
    out.append(right_angle(foot, N, sub(P, foot), 0.16, view))
    out.append(f"\\node[accent, right, font=\\small] at {view(mul(0.5, (foot[0] + X[0], foot[1] + X[1], foot[2] + X[2])))} "
               f"{{$\\tfrac57$}};")
    out.append(f"\\fill[ink] {view(X)} circle (1.6pt) node[above right] {{$\\mathbf{{q}} = (1,1,1)$}};")
    out.append(f"\\fill[ink] {view(foot)} circle (1.4pt);")
    out.append(f"\\fill[ink] {view(P)} circle (1.5pt) node[below] {{$\\mathbf{{p}} = P$}};")
    for p, name, where in [(Q, "Q", "below right"), (R, "R", "left")]:
        out.append(f"\\fill[ink] {view(p)} circle (1.5pt) node[{where}] {{${name}$}};")
    return "\n".join(out)
