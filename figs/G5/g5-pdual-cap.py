"""G5, Chapter 11, fig:pdual-cap. The cap product of a 1-cochain with a 2-simplex.

The triangle has the vertices v0 = (0, 0), v1 = (1.6, 1.25) and v2 = (3.2, 0). For p = 1 and n = 2 the front face
[v0, ..., vp] = [v0, v1] is read by phi and drawn in ink, the back face [vp, ..., vn] = [v1, v2] is the result and
is drawn thick in the accent colour, and the third edge [v0, v2] is dashed grey, since the cap product does not use
it. The program checks that the front face and the back face share the vertex v1 and leave out the edge [v0, v2].
"""

import numpy as np

from mhb.figlib import FULL, figure

V = [np.array([0.0, 0.0]), np.array([1.6, 1.25]), np.array([3.2, 0.0])]
P, N = 1, 2
FRONT = list(range(0, P + 1))
BACK = list(range(P, N + 1))
assert FRONT == [0, 1] and BACK == [1, 2] and set(FRONT) & set(BACK) == {1}
assert {(0, 1), (1, 2), (0, 2)} - {tuple(FRONT), tuple(BACK)} == {(0, 2)}

ALT = ("A triangle sigma with the vertices v zero at the lower left, v one at the top and v two at the lower right. "
       "The left edge from v zero to v one is marked phi: the cochain reads it. The right edge from v one to v two "
       "is thick in the accent colour: it is the result. The bottom edge is dashed grey. Below, the formula phi cap "
       "sigma equals phi of the front edge times the back edge.")


@figure("g5-pdual-cap", size=(FULL * 0.62, 1.75), alt=ALT)
def plot(c):
    c.region(V, color="accent", k=0.92)
    c.segment(V[0], V[2], color="muted", width=0.8, dash="dashed")
    c.segment(V[0], V[1], color="ink", width=1.2)
    c.segment(V[1], V[2], color="accent", width=2.0)
    for p, q, col in ((V[0], V[1], "ink"), (V[1], V[2], "accent")):
        c.arrow(p + 0.44 * (q - p), p + 0.56 * (q - p), color=col, width=1.2)
    c.label((0.62, 0.86), r"\varphi", pos="left", size="footnotesize")
    c.label((2.58, 0.86), r"\sigma | [v_1, v_2]", pos="right", color="accent", size="footnotesize")
    for k, pos in zip(range(3), ("below left", "above", "below right")):
        c.point(V[k], f"v_{k}", pos=pos, r=2.0, size="footnotesize")
    c.label((1.6, 0.42), r"\sigma", pos="center", size="footnotesize")
    c.label((1.6, -0.32), r"\varphi \frown \sigma = \varphi(\sigma | [v_0, v_1]) \, \sigma | [v_1, v_2]",
            pos="below", size="footnotesize")
    c.view(-1.9, 5.1, -0.85, 1.55)
