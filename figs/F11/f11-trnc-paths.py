"""F11, Chapter 7, fig:trnc-paths. The family code(u, -) over T = ||A||_{n+1} and the transport along q : u = v.

A horizontal base line stands for T, with the points u = |x|_{n+1} and v = |y|_{n+1}. An arc q from u to v lies just
above the line. Over u and over v stand vertical segments, the fibers code(u, u) and code(u, v) = ||x = y||_n. The
point r(u) = |refl_x|_n lies on the first fiber, and a dashed arc carries it to encode(u, v, q) on the second fiber.
The program checks that the points lie on their fibers and the fibers over their base points, that the arcs start and
end at the right points, and that every label keeps clear of every line.
"""

import numpy as np

from f11trnc import arc, clear, mid_arrow, shorten, spot
from mhb.figlib import figure

W, H = 4.6, 2.05
YB = 0.45
U, V = np.array([1.45, YB]), np.array([3.05, YB])
F0, F1 = 0.95, 1.7
FU = np.array([[U[0], F0], [U[0], F1]])
FV = np.array([[V[0], F0], [V[0], F1]])
RU, EN = np.array([U[0], 1.3]), np.array([V[0], 1.3])
BASE = np.array([[0.25, YB], [4.35, YB]])
Q = arc(U, V, 0.17)
TR = arc(*shorten(RU, EN, 0.06), 0.2)
assert FU[0, 0] == U[0] and FV[0, 0] == V[0] and F0 < RU[1] < F1 and F0 < EN[1] < F1
assert np.allclose(Q[0], U) and np.allclose(Q[-1], V) and np.all(Q[:, 1] >= YB - 1e-12) and Q[:, 1].max() < F0
LINES = [BASE, FU, FV, Q, TR]
LABS = [
    (spot(U, "below", (0.27, 0.06)), (0.27, 0.06), r"u = \lvert x \rvert_{n+1}"),
    (spot(V, "below", (0.27, 0.06)), (0.27, 0.06), r"v = \lvert y \rvert_{n+1}"),
    (np.array([3.95, YB + 0.13]), (0.36, 0.06), r"T = \lVert A \rVert_{n+1}"),
    (spot(Q[20], "above", (0.04, 0.05), 0.06), (0.04, 0.05), r"q"),
    (spot(RU, "left", (0.5, 0.06), 0.07), (0.5, 0.06), r"r(u) = \lvert \mathrm{refl}_x \rvert_n"),
    (spot(EN, "right", (0.45, 0.06), 0.07), (0.45, 0.06), r"\mathrm{encode}(u, v, q)"),
    (spot(FU[1], "above", (0.3, 0.06)), (0.3, 0.06), r"\mathrm{code}(u, u)"),
    (spot(FV[1], "above", (0.66, 0.06)), (0.66, 0.06), r"\mathrm{code}(u, v) = \lVert x = y \rVert_n"),
]
for q, half, _ in LABS:
    assert clear(q, half, LINES), q
    assert half[0] < q[0] < W - half[0] and half[1] < q[1] < H - half[1]
ALT = ("A horizontal line T, the n plus 1 truncation of A, with two points u and v. A short arc q goes from u to v "
       "above the line. Over u and over v stand vertical segments, the fibers code of u, u and code of u, v, which is "
       "the n-truncation of x equals y. On the first fiber sits the point r of u, the class of refl x. A dashed arrow "
       "goes from it to the point encode of u, v, q on the second fiber.")


@figure("f11-trnc-paths", size=(W, H), alt=ALT)
def paths(c):
    c.view(0, W, 0, H)
    c.path(BASE, color="ink", width=0.8)
    c.path(FU, color="series1", width=1.0)
    c.path(FV, color="series1", width=1.0)
    c.curve(Q, color="series2", width=0.9)
    mid_arrow(c, Q, color="series2", at=0.75)
    c.path(TR, color="muted", width=0.7, dash="dashed", arrow="->")
    for p in (U, V, RU, EN):
        c.point(p, r=2.0)
    for q, _, t in LABS:
        c.label(q, t, pos="center", size="scriptsize", color="series2" if t == "q" else "ink")
