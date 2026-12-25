"""N2, Chapter 12, fig:li-path-independence.

Two paths from O = (0, 0) to P = (1, 2): the segment gamma_1(t) = (t, 2t), and the path gamma_2 along the x-axis to
(1, 0) and then up to (1, 2). (a) In the field (y, x), the gradient of xy, both line integrals are 2. (b) In the
rotation field (-y, x) the segment gives 0 and the other path gives 2.

The method: the program computes the four line integrals by Simpson's rule on each straight piece.
"""

import numpy as np

from mhb.figlib import FULL, figure

O, M, P = np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([1.0, 2.0])
GRAD = lambda p: np.array([p[1], p[0]])
ROT = lambda p: np.array([-p[1], p[0]])


def seg(F, p, q, n=100):
    h = lambda t: F(p + t * (q - p)) @ (q - p)
    return (h(0) + h(1) + sum((4 if k % 2 else 2) * h(k / n) for k in range(1, n))) / (3 * n)


assert abs(seg(GRAD, O, P) - 2) < 1e-12 and abs(seg(GRAD, O, M) + seg(GRAD, M, P) - 2) < 1e-12
assert abs(seg(ROT, O, P)) < 1e-12 and abs(seg(ROT, O, M) + seg(ROT, M, P) - 2) < 1e-12
GRID = [(x, y) for x in np.arange(-0.5, 1.6, 0.5) for y in np.arange(-0.5, 2.6, 0.5)]
ALT = ("Two panels with grey arrows and the same two paths from the origin to the point (1, 2): a straight segment, "
       "and a path that goes right along the x-axis and then straight up. (a) Above the x-axis and right of the "
       "y-axis the arrows point up and right, steeply near the x-axis and almost flat near the y-axis. (b) The "
       "arrows go around the origin counterclockwise.")


@figure("n2-path-independence", size=(FULL, 2.6), panels=2, alt=ALT)
def paths(a, b):
    for c, F, name in ((a, GRAD, "(y, x)"), (b, ROT, "(-y, x)")):
        c.view(-0.8, 1.9, -0.7, 2.6)
        for x, y in GRID:
            v = F(np.array([x, y]))
            q = (x + 0.15 * v[0], y + 0.15 * v[1])
            if v @ v > 1e-12 and -0.8 < q[0] < 1.9 and -0.7 < q[1] < 2.6:
                c.arrow((x, y), (x + 0.15 * v[0], y + 0.15 * v[1]), color="light", width=0.5)
        c.curve([tuple(O), tuple(P)])
        c.arrow(tuple(O + 0.45 * (P - O)), tuple(O + 0.55 * (P - O)), color="accent", width=1.2)
        c.curve([tuple(O), tuple(M), tuple(P)], color="ink", width=0.8, dash="dashed")
        c.arrow((0.45, 0), (0.55, 0), color="ink", width=0.8)
        c.arrow((1, 0.95), (1, 1.05), color="ink", width=0.8)
        c.point(tuple(O), r"O", pos="below left")
        c.point(tuple(P), r"P", pos="above")
        c.label((0.3, 0.75), r"\boldsymbol{\gamma}_1", pos="left", color="accent")
        c.label((1, 1.4), r"\boldsymbol{\gamma}_2", pos="right")
        c.caption = rf"$\mathbf{{F}} = {name}$"
