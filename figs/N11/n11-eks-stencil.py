"""N11, Chapter 10, fig:eks-stencil. The neighbors and the weights of three second-order operators in the plane.

The equation is a11 u_xx + 2 a12 u_xy + a22 u_yy = sum w_e (u(x + h e) - 2 u(x) + u(x - h e)) / h^2 for polynomials of
degree 2. The program checks this identity A = sum w_e e e^T and that all weights are >= 0.
"""

import math

from mhb.figlib import FULL, figure

CASES = (((1, 0, 1), {(1, 0): 1, (0, 1): 1}),
         ((3, 2, 3), {(1, 0): 1, (0, 1): 1, (1, 1): 2}),
         ((80.2, 39.6, 20.8), {(1, 0): 1, (0, 1): 1, (2, 1): 19.8}))
for (A11, A12, A22), W in CASES:
    assert all(w >= 0 for w in W.values())
    assert abs(sum(w * e[0] ** 2 for e, w in W.items()) - A11) < 1e-9
    assert abs(sum(w * e[0] * e[1] for e, w in W.items()) - A12) < 1e-9
    assert abs(sum(w * e[1] ** 2 for e, w in W.items()) - A22) < 1e-9
    MEAN, HALF = (A11 + A22) / 2, math.hypot((A11 - A22) / 2, A12)
    print("eigenvalues", round(MEAN - HALF, 9), round(MEAN + HALF, 9))
assert min(80.2, 20.8) < 39.6       # nine points are not enough for the third matrix

ALT = ("Three grids of points. (a) A center with four neighbors, right, left, up and down, each with the weight 1. "
       "(b) The same with two more neighbors on the diagonal, of weight 2. (c) The four neighbors of weight 1, the "
       "point two steps right and one step up, and the opposite point, both of weight 19.8.")


@figure("n11-eks-stencil", size=(FULL * 0.95, 1.7), panels=3, aspect="equal", alt=ALT)
def draw(*panels):
    for c, (_, weights) in zip(panels, CASES):
        c.view(-2.5, 2.5, -1.6, 1.6)
        for i in range(-2, 3):
            for j in range(-1, 2):
                c.point((i, j), color="muted", r=0.9)
        for e, w in weights.items():
            for s in (1, -1):
                q = (s * e[0], s * e[1])
                colour = "ink" if w == 1 else "accent"
                c.segment((0, 0), q, color=colour, width=0.9 if w == 1 else 1.6)
                c.point(q, color=colour, r=2.2)
        c.point((0, 0), color="ink", r=2.6)
        for e, w in weights.items():
            pos = {(1, 0): "below right", (0, 1): "above left", (1, 1): "above right", (2, 1): "above"}[e]
            c.label(e, f"{w}", pos=pos, size="footnotesize", color="ink" if w == 1 else "accent")
