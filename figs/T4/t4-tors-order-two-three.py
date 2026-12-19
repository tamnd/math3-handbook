"""T4, Chapter 3, fig:tors-order-two-three.

Left: y^2 = x^3 - x, whose three points of order 2, (-1, 0), (0, 0) and (1, 0), are the points with y = 0, where the
tangent is vertical. Right: y^2 = x^3 + 1 and its two real points of order 3, (0, 1) and (0, -1). They are flexes:
the tangents y = 1 and y = -1 meet the curve only there, three times, since x^3 + 1 = 1 has the triple root 0.

The method: the program checks that the roots of x^3 - x are -1, 0, 1, that psi_3 = 3x^4 + 12x = 3x(x^3 + 4) for
y^2 = x^3 + 1 has the real roots 0 and -cbrt(4), and that x^3 + 1 < 0 at -cbrt(4), so only x = 0 gives real points.
"""

import math

from mhb.figlib import FULL, figure

assert all(x ** 3 - x == 0 for x in (-1, 0, 1))
R4 = -(4 ** (1 / 3))
psi3 = lambda x: 3 * x ** 4 + 12 * x  # noqa: E731
assert psi3(0) == 0 and abs(psi3(R4)) < 1e-9 and R4 ** 3 + 1 < 0


def branch(g, x0, x1, n=300):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


def oval(g, x0, x1, n=200):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)][1:]


ALT = ("Two panels. Left: a curve in two pieces, an oval through (-1, 0) and (0, 0) and a branch through (1, 0); the "
       "three points on the x-axis are marked, each with a short vertical tangent. Right: a curve opening to the "
       "right from (-1, 0), with the points (0, 1) and (0, -1) marked and the horizontal lines y = 1 and y = -1 "
       "drawn through them, touching the curve there.")


@figure("t4-tors-order-two-three", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def two_three(a, b):
    g = lambda x: x ** 3 - x  # noqa: E731
    a.view(-1.6, 2.1, -1.8, 1.8)
    a.axes(-1.4, 1.8, -1.6, 1.6, xticks=(), yticks=(), over=0.15, zero="")
    a.curve(oval(g, -1.0, 0.0))
    a.curve(branch(g, 1.0, 1.65))
    for x, w in ((-1, "below left"), (0, "below right"), (1, "below right")):
        a.segment((x, -0.45), (x, 0.45), color="muted", width=0.7, dash="dashed")
        a.point((x, 0), f"({x}, 0)", pos=w)
    a.caption = "Order 2"
    b.view(-1.6, 2.1, -3.0, 3.0)
    b.axes(-1.4, 1.8, -2.8, 2.8, xticks=(), yticks=(), over=0.15, zero="")
    b.curve(branch(lambda x: x ** 3 + 1, -1.0, 1.9))
    for y, w in ((1, "above left"), (-1, "below left")):
        b.segment((-1.2, y), (1.6, y), color="muted", width=0.7, dash="dashed")
        b.point((0, y), f"(0, {y})", pos=w)
    b.caption = "Order 3"
