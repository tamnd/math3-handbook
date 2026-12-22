"""N11, Chapter 4, fig:edq-flatten. The map that flattens the boundary, on a half-ball with its grid.

The map is (y1, y2) -> (y1, y2 + psi(y1)). The program checks with difference quotients that its determinant is 1.
"""

import math

from mhb.figlib import FULL, figure


def psi(t):
    return 0.28 * math.sin(2.4 * t) + 0.12 * t * t


def phi(y):
    return y[0], y[1] + psi(y[0])


for P in ((0.1, 0.2), (-0.5, 0.4), (0.7, 0.1)):
    d = 1e-5
    A = [(phi((P[0] + d, P[1]))[i] - phi((P[0] - d, P[1]))[i]) / (2 * d) for i in (0, 1)]
    B = [(phi((P[0], P[1] + d))[i] - phi((P[0], P[1] - d))[i]) / (2 * d) for i in (0, 1)]
    assert abs(A[0] * B[1] - A[1] * B[0] - 1) < 1e-6
assert psi(0) == 0

ALT = ("(a) A region above a wavy curve. Over the middle of the curve lies the bent image of a half-disc with a grid"
       " of vertical segments and of curves parallel to the boundary. (b) The half-disc on a straight line, with the"
       " straight grid.")
ARC = [(math.cos(math.pi * i / 60), math.sin(math.pi * i / 60)) for i in range(61)]


@figure("n11-edq-flatten", size=(FULL * 0.95, 1.9), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    edge = [(i / 50, psi(i / 50)) for i in range(-65, 66)]
    one.view(-1.3, 1.3, -0.35, 1.45)
    two.view(-1.3, 1.3, -0.35, 1.45)
    one.polygon(edge + [(1.3, 1.45), (-1.3, 1.45)], fill="light!35", color="light!35", width=0.2, layer=0)
    two.polygon([(-1.3, 0), (1.3, 0), (1.3, 1.45), (-1.3, 1.45)], fill="light!35", color="light!35", width=0.2,
                layer=0)
    for c, f in ((one, phi), (two, lambda y: y)):
        c.polygon([f((i / 50, 0)) for i in range(-50, 51)] + [f(y) for y in ARC], fill="accent!15",
                  color="accent", width=1.0, layer=1)
        for i in range(-3, 4):
            t = i / 4
            c.path([f((t, 0)), f((t, math.sqrt(1 - t * t)))], color="accent", width=0.5)
        for j in range(1, 4):
            w = math.sqrt(1 - (j / 4) ** 2)
            c.path([f((w * k / 30, j / 4)) for k in range(-30, 31)], color="accent", width=0.5)
        c.path([f((i / 50, 0)) for i in range(-65, 66)], color="ink", width=1.5)
        c.point(f((0, 0)), color="ink", r=1.8)
    one.label((-1.05, 1.2), "U", pos="center", size="footnotesize")
    one.label((0, 0), "x_0", pos="below right", size="footnotesize", gap=3)
    two.label((-0.95, 0.85), "B_R^+", pos="center", size="footnotesize")
    two.label((0, 0), "0", pos="below", size="footnotesize", gap=3)
    two.label((1.2, 0), "y_1", pos="below", size="footnotesize", gap=3)
