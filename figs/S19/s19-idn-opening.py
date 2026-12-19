"""S19, Chapter 8, fig:idn-opening (index.md).

The point P(t) on the unit circle for t = 2.4 (in the second quadrant), with the right triangle O, (cos t, 0), P(t). Its
legs have the lengths |cos t| and |sin t| and its hypotenuse is 1, so cos^2 t + sin^2 t = 1.
"""
import math

from mhb.figlib import figure

from uci_draw import frame, sweep

t = 2.4
x, y = math.cos(t), math.sin(t)
assert x < 0 < y and abs(x * x + y * y - 1) < 1e-12


@figure("s19-idn-opening", size=(2.8, 2.8), alt="The unit circle with the point P(t) in the second quadrant. A right triangle has the vertices O, the point (cos t, 0) on the negative x-axis, and P(t). Its horizontal leg has the length |cos t|, its vertical leg has the length |sin t|, and its hypotenuse OP has the length 1.")
def opening(a):
    frame(a)
    sweep(a, math.degrees(t), r=0.22)
    a.polygon([(0, 0), (x, 0), (x, y)], fill="light", color="accent")
    a.right_angle((x, 0), (0, 0), (x, y), color="ink")
    a.point((x, y), "P(t)", pos="above left")
    a.label(((x + 0) / 2, y / 2), "1", pos="above right", size="footnotesize")
    a.label((x / 2, 0), "|\\cos t|", pos="below", size="scriptsize")
    a.label((x, 0.3 * y), "|\\sin t|", pos="right", size="scriptsize")
    a.label((0, 0), "O", pos="below right", size="footnotesize")
