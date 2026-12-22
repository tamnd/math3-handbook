"""G7, Chapter 8, fig:cdiv-extend. The lines through p = (0, 0) and a point q of y^2 = x^3 - x, as q moves to p.

The program checks that the points q lie on the curve and that the inverse slopes x/y = y/(x^2 - 1) go to 0, the inverse
slope of the tangent line x = 0.
"""

import math

from mhb.figlib import WIDE, figure, style


def y(x):
    return math.sqrt(max(x**3 - x, 0.0))


Q = [(x, y(x)) for x in (-0.85, -0.5, -0.2, -0.05)]
for a, b in Q:
    assert abs(b * b - a**3 + a) < 1e-12 and abs(a / b - b / (a * a - 1)) < 1e-12
INV = [abs(a / b) for a, b in Q]
assert INV == sorted(INV, reverse=True) and INV[-1] < 0.23 and abs(y(-1e-8) / (1e-16 - 1)) < 1.1e-4

ALT = ("The oval and the branch of a real cubic. Grey lines join the point p at the right end of the oval to points q on "
       "the oval. As q comes closer to p the lines become steeper. The vertical tangent line at p is heavier.")


@figure("g7-cdiv-extend", size=(WIDE * 0.72, 2.5), alt=ALT)
def extend(c):
    c.view(-1.75, 1.95, -1.5, 1.5)
    for i, q in enumerate(Q):
        c.line((0, 0), q, color="muted", width=style.CONSTR)
    c.segment((0, -1.5), (0, 1.5), color="accent", width=style.CURVE)
    n = 120
    xs = [-(1 - math.cos(math.pi * i / n)) / 2 for i in range(n + 1)]
    c.polygon([(x, y(x)) for x in xs] + [(x, -y(x)) for x in reversed(xs)], color="ink", width=style.CURVE)
    ys = [-1.6 + 3.2 * i / n for i in range(n + 1)]
    pts = []
    for v in ys:                                                   # the branch as a graph over y
        a, b = 1.0, 3.0
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if m**3 - m < v * v else (a, m)
        pts.append((a, v))
    c.curve(pts, color="ink")
    for i, q in enumerate(Q):
        c.point(q, color="ink", r=1.5)
    c.label(Q[0], "q", pos="above left", size="footnotesize", gap=3)
    c.point((0, 0), color="accent")
    c.label((0, 0), "p", pos="right", size="footnotesize", gap=4)
    c.label((0, -1.35), "x = 0", pos="right", size="footnotesize", gap=4)
