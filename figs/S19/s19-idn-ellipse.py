"""S19, Chapter 8, fig:idn-ellipse (04-idn-simplify.md).

The point (3 cos t, 2 sin t) for t = 1 and the curve it traces as t runs from 0 to 2*pi: the ellipse x^2/9 + y^2/4 = 1.
"""
import math

from mhb.figlib import figure

t0 = 1.0
for i in range(100):
    t = i / 15
    x, y = 3 * math.cos(t), 2 * math.sin(t)
    assert abs(x * x / 9 + y * y / 4 - 1) < 1e-12
Q = (3 * math.cos(t0), 2 * math.sin(t0))


@figure("s19-idn-ellipse", size=(3.6, 2.6), alt="Axes with an oval curve through the points (3, 0), (0, 2), (-3, 0) and (0, -2). A point Q on the curve in the first quadrant is marked as (3 cos t, 2 sin t). The curve is the unit circle stretched by 3 in the direction of the x-axis and by 2 in the direction of the y-axis.")
def ellipse(a):
    a.axes(-3.6, 3.6, -2.6, 2.6, xticks=(), yticks=(), zero="")
    a.curve([(3 * math.cos(2 * math.pi * i / 120), 2 * math.sin(2 * math.pi * i / 120)) for i in range(121)], color="accent")
    a.circle((0, 0), 1, color="muted")
    a.point(Q, "(3\\cos t, 2\\sin t)", pos="above right", size="scriptsize")
    a.label((3, 0), "3", pos="below right", size="scriptsize")
    a.label((0, 2), "2", pos="above left", size="scriptsize")
    a.label((1, 0), "1", pos="below right", size="scriptsize")
