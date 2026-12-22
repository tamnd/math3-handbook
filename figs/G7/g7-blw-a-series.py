"""G7, Chapter 9, fig:blw-a-series. The curve y^2 = x^6 and its strict transforms after one, two and three blow-ups.

The branches y = x^3 and y = -x^3 become y_i = x^(3 - i) and y_i = -x^(3 - i). The program checks the equations and the step
y = x y_1 at each point.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

R = 1.25
x = np.linspace(-R, R, 101)
for i in range(4):
    assert np.allclose((x**(3 - i))**2, x**(6 - 2 * i))
    if i:
        assert np.allclose(x * x**(3 - i), x**(4 - i))

ALT = ("Four panels, each with two curves. In the first the two curves touch closely at the origin, in the second they touch, in "
       "the third they cross, and in the fourth they are two parallel lines. The last three panels have a thick vertical "
       "line through the marked points.")
NAMES = ["y^2 = x^6", "y_1^2 = x^4", "y_2^2 = x^2", "y_3^2 = 1"]


@figure("g7-blw-a-series", size=(FULL, 1.6), panels=4, alt=ALT)
def series(*cs):
    for i, c in enumerate(cs):
        c.view(-R, R, -1.5, 1.5)
        if i:
            c.segment((0, -1.5), (0, 1.5), color="series2", width=1.4)
            c.label((0, -1.2), "E", pos="right", color="series2", size="footnotesize")
        for s in (1, -1):
            c.path(np.column_stack([x, s * x**(3 - i)]), color="series1" if s > 0 else "ink", width=style.CURVE)
        for p in ([(0, 0)] if i < 3 else [(0, 1), (0, -1)]):
            c.point(p, color="ink", r=2.0)
        c.caption = f"${NAMES[i]}$"
