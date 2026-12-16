"""N5, Chapter 5, fig:laur-essential.

The level curves |e^{1/z}| = e^t, that is Re(1/z) = t, for t = +-1, +-2, +-4, and the imaginary axis (t = 0). They
are the circles with centres 1/(2t) and radii 1/(2|t|), through 0 and tangent to the imaginary axis.

The method: the program checks Re(1/z) = t at sample points of each circle.
"""

import cmath
import math

from mhb.figlib import HALF, figure

TS = [1, 2, 4, -1, -2, -4]
for t in TS:
    c, r = 1 / (2 * t), 1 / (2 * abs(t))
    for k in range(1, 24):
        z = c + r * cmath.exp(2j * math.pi * k / 24)
        if abs(z) > 1e-9:
            assert abs((1 / z).real - t) < 1e-9
ALT = ("Six circles through the origin, three on the right and three on the left, all tangent to the vertical "
       "axis at 0. The largest have radius one half. The vertical axis is drawn too.")


@figure("n5-laur-essential", size=(HALF, 2.0), aspect="equal", alt=ALT)
def essential(a):
    a.view(-1.15, 1.15, -0.62, 0.62)
    a.segment((0, -0.58), (0, 0.58), color="ink", width=0.6)
    a.segment((-1.1, 0), (1.1, 0), color="muted", width=0.4)
    for t in TS:
        a.circle((1 / (2 * t), 0), 1 / (2 * abs(t)), color="series1" if t > 0 else "series2", width=0.8)
    a.label((1.0, 0.0), "t = 1", pos="above right", size="scriptsize", color="series1")
    a.label((-1.0, 0.0), "t = -1", pos="above left", size="scriptsize", color="series2")
    a.point((0, 0), hollow=True)
