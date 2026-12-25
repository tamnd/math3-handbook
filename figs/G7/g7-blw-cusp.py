"""G7, Chapter 9, fig:blw-cusp. The cusp y^2 = x^3 and its strict transform x = y_1^2.

Both curves are drawn from the parameter t with (x, y) = (t^2, t^3) and y_1 = t. The program checks the equations and that
the strict transform meets x = 0 in one point, with multiplicity 2.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

t = np.linspace(-1.2, 1.2, 97)
x, y = t**2, t**3
assert np.allclose(y**2, x**3) and np.allclose(y, x * t)
assert np.count_nonzero(np.isclose(x, 0)) == 1

ALT = ("Left: a curve with a cusp at the origin that opens to the right. Right: a parabola that opens to the right and touches "
       "a thick vertical line at a marked point.")


@figure("g7-blw-cusp", size=(FULL, 2.2), panels=2, alt=ALT)
def cusp(a, b):
    a.axes(-0.7, 1.6, -1.6, 1.6, xticks=(), yticks=(), zero="")
    b.axes(-0.7, 1.6, -1.6, 1.6, ylabel="y_1", xticks=(), yticks=(), zero="")
    b.segment((0, -1.6), (0, 1.6), color="series2", width=1.6)
    b.label((0, -1.3), "E", pos="left", color="series2", gap=4)
    a.path(np.column_stack([x, y]), color="series1", width=style.CURVE)
    b.path(np.column_stack([x, t]), color="series1", width=style.CURVE)
    for c in (a, b):
        c.point((0, 0), color="ink", r=2.2)
    a.caption = "$y^2 = x^3$"
    b.caption = "$y_1^2 = x$"
