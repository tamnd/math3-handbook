"""G5, Chapter 10, fig:cup-front-back. The front face and the back face of a 2-simplex.

The triangle has the vertices v0 = (0, 0), v1 = (1.6, 1.25) and v2 = (3.2, 0). The front face [v0, v1] is drawn in
the first series colour and fed to alpha, the back face [v1, v2] in the second and fed to beta, and the third edge
[v0, v2] is dashed grey, since the cup product does not read it. The program checks that the front face and the back
face of [v0, v1, v2] for p = q = 1 are [v0, v1] and [v1, v2], that they share v1, and that the edge they leave out
is [v0, v2].
"""

import numpy as np

from mhb.figlib import FULL, figure

V = [np.array([0.0, 0.0]), np.array([1.6, 1.25]), np.array([3.2, 0.0])]
P, Q = 1, 1
FRONT = list(range(0, P + 1))
BACK = list(range(P, P + Q + 1))
assert FRONT == [0, 1] and BACK == [1, 2] and set(FRONT) & set(BACK) == {1}
EDGES = {(0, 1), (1, 2), (0, 2)}
assert EDGES - {tuple(FRONT), tuple(BACK)} == {(0, 2)}

ALT = ("A triangle with the vertices v zero at the lower left, v one at the top and v two at the lower right. The "
       "left edge from v zero to v one is coloured and marked alpha, the right edge from v one to v two has a second "
       "colour and is marked beta, and the bottom edge is dashed grey. Below, the formula alpha cup beta of sigma "
       "equals alpha of the front edge times beta of the back edge.")


@figure("g5-cup-front-back", size=(FULL * 0.62, 1.75), alt=ALT)
def plot(c):
    c.region(V, color="series1", k=0.9)
    c.segment(V[0], V[2], color="muted", width=0.8, dash="dashed")
    c.segment(V[0], V[1], color="series1", width=1.6)
    c.segment(V[1], V[2], color="series2", width=1.6)
    for p, q, col in ((V[0], V[1], "series1"), (V[1], V[2], "series2")):
        c.arrow(p + 0.44 * (q - p), p + 0.56 * (q - p), color=col, width=1.2)
    c.label((0.62, 0.86), r"\text{front } [v_0, v_1] \to \alpha", pos="left", color="series1",
            size="footnotesize")
    c.label((2.58, 0.86), r"\text{back } [v_1, v_2] \to \beta", pos="right", color="series2",
            size="footnotesize")
    for k, pos in zip(range(3), ("below left", "above", "below right")):
        c.point(V[k], f"v_{k}", pos=pos, r=2.0, size="footnotesize")
    c.label((1.6, 0.42), r"\sigma", pos="center", size="footnotesize")
    c.label((1.6, -0.32), r"(\alpha \smile \beta)(\sigma) = \alpha([v_0, v_1]) \, \beta([v_1, v_2])", pos="below",
            size="footnotesize")
    c.view(-1.9, 5.1, -0.85, 1.55)
