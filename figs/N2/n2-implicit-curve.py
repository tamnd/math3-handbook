"""N2, Chapter 8, fig:inv-implicit-curve.

(a) The circle x^2 + y^2 = 1. In a box around (0.6, 0.8) it is the graph of y = sqrt(1 - x^2), in a box around
(0.6, -0.8) the graph of y = -sqrt(1 - x^2). In no box around (1, 0) is it a graph over the x-axis: to the left of
x = 1 each vertical line meets it twice, to the right not at all. There F_y = 2y = 0. (b) The proof of the theorem
for F(x, y) = x^2 + y^2 near (a, b) = (0.6, 0.8): in the box [a - d, a + d] x [b - k, b + k], F_y > 0, so F
increases along each vertical segment; F < 1 on the bottom edge and F > 1 on the top edge, so each vertical segment
meets the curve exactly once.

The method: the program checks the signs of F - 1 on the bottom and top edges of the box of panel (b), that F_y > 0
in it, and that each box of panel (a) meets the circle in a graph (one point on each vertical line of a fine set).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

F = lambda x, y: x * x + y * y
A, B, D, K = 0.6, 0.8, 0.15, 0.2
xs = np.linspace(A - D, A + D, 41)
assert all(F(x, B - K) < 1 < F(x, B + K) for x in xs)
assert all(2 * y > 0 for y in np.linspace(B - K, B + K, 11))
for x in xs:
    ys = [y for y in (math.sqrt(1 - x * x), -math.sqrt(1 - x * x)) if B - K <= y <= B + K]
    assert len(ys) == 1
ts = np.linspace(0, 2 * math.pi, 241)
circle = [(math.cos(t), math.sin(t)) for t in ts]


def box(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


ALT = ("Left: the unit circle with three small boxes. In the boxes at the upper and lower right the arc is the "
       "graph of a function of x; the box around the point (1, 0) holds an arc that turns back, so no function of x "
       "describes it. Right: a close view of one box, with minus signs along its bottom edge and plus signs along "
       "its top edge, an arrow pointing up, and the arc crossing each vertical line of the box once.")


@figure("n2-implicit-curve", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def implicit_curve(a, b):
    a.view(-1.3, 1.4, -1.3, 1.3)
    a.axes(-1.3, 1.4, -1.3, 1.3, xticks=(-1, 1), yticks=(-1, 1), xticklabels=("", ""), yticklabels=("", ""))
    for p, t, pos in (((-1, 0), "-1", "below left"), ((1, -0.3), "1", "below"),
                      ((0, -1), "-1", "below left"), ((0, 1), "1", "above left")):
        a.label(p, t, pos=pos, size="footnotesize", gap=2.6)
    a.path(circle, color="ink", width=1.0)
    a.region(box(A - D, A + D, B - K, B + K), color="accent", k=0.75, edge="accent")
    a.region(box(A - D, A + D, -B - K, -B + K), color="accent", k=0.75, edge="accent")
    a.region(box(0.82, 1.18, -0.3, 0.3), color="ink", k=0.85, edge="muted")
    up = [(x, math.sqrt(1 - x * x)) for x in np.linspace(A - D, A + D, 21)]
    down = [(x, -math.sqrt(1 - x * x)) for x in np.linspace(A - D, A + D, 21)]
    a.path(up, color="accent", width=1.4)
    a.path(down, color="accent", width=1.4)
    a.point((0.6, 0.8), pos="above left")
    a.point((1, 0))
    a.label((1.18, 0.2), "(1, 0)", pos="above right")
    a.caption = "graphs near most points"
    b.view(0.35, 0.95, 0.5, 1.1)
    b.polygon(box(A - D, A + D, B - K, B + K), color="muted", width=0.6)
    b.path([(x, math.sqrt(1 - x * x)) for x in np.linspace(0.42, 0.8, 39)], color="accent", width=1.2)
    for x in np.linspace(A - D, A + D, 7)[1:-1]:
        b.label((x, B - K), "-", pos="below", size="footnotesize")
        b.label((x, B + K), "+", pos="above", size="footnotesize")
    b.arrow((A + D + 0.04, B - K + 0.02), (A + D + 0.04, B + K - 0.02), color="ink", width=0.6)
    b.label((A + D + 0.04, B), "F_y > 0", pos="right", size="footnotesize")
    b.point((A, B), "(a, b)", pos="below left")
    b.caption = "the proof: one crossing on each vertical line"
