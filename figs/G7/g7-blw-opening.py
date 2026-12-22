"""G7, Chapter 9, fig:blw-opening. The node y^2 = x^3 + x^2 and the curve x = y_1^2 - 1 of the slopes.

The program draws both curves from the parameter y_1 and checks the equation of the node at each point, and that the
points with the slopes 1 and -1 are the points over the origin.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

s = np.linspace(-1.55, 1.55, 125)
X, Y = s**2 - 1, s * (s**2 - 1)
assert np.allclose(Y**2, X**3 + X**2) and np.allclose(Y, X * s)
assert all(c**2 - 1 == 0 for c in (1, -1))

ALT = ("Left: a curve that crosses itself at the origin, with the two dashed tangent lines there. Right: a parabola that "
       "opens to the right. It meets the vertical line x = 0 in two marked points at the heights 1 and -1.")


@figure("g7-blw-opening", size=(FULL, 2.5), panels=2, alt=ALT)
def opening(a, b):
    a.axes(-1.3, 1.45, -1.9, 1.9, xticks=(), yticks=(), zero="")
    b.axes(-1.3, 1.45, -1.9, 1.9, ylabel="y_1", xticks=(), yticks=(), zero="")
    for c in (1, -1):
        a.segment((-0.95, -0.95 * c), (0.95, 0.95 * c), color="series2" if c > 0 else "series3", dash="dashed", width=0.6)
    a.path(np.column_stack([X, Y]), color="series1", width=style.CURVE)
    a.point((0, 0), color="ink", r=2.2)
    b.path(np.column_stack([X, s]), color="series1", width=style.CURVE)
    b.point((0, 1), "1", pos="above left", color="series2", r=2.2)
    b.point((0, -1), "-1", pos="below left", color="series3", r=2.2)
    a.caption = "$y^2 = x^3 + x^2$"
    b.caption = "$y_1^2 = x + 1$"
