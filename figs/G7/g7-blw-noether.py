"""G7, Chapter 9, fig:blw-noether. Two cusps with the same tangent line, and their strict transforms.

The cusps y^2 = c x^3 with c = 1 and c = 2 become the parabolas y_1^2 = c x with y = x y_1, and the lines y_1 = c x_1 with
x = x_1 y_1. The program checks the equations and the sum 4 + 1 + 1 = 6 of the products of the multiplicities. The number 6 is
the dimension of k[x, y]/(y^2, x^3).
"""

import numpy as np

from mhb.figlib import FULL, figure, style

T = np.linspace(-1.1, 1.1, 89)
CURVES = {}
for c in (1, 2):
    x, y1 = T**2, np.sqrt(c) * T
    y = x * y1
    x1 = y1 / c
    assert np.allclose(y**2, c * x**3) and np.allclose(y1**2, c * x) and np.allclose(x, x1 * y1)
    CURVES[c] = [(x, y), (x, y1), (x1, y1)]
assert 2 * 2 + 1 * 1 + 1 * 1 == len([(i, j) for i in range(3) for j in range(2)])

ALT = ("Three panels. Left: two cusps with the same tip. Middle: two parabolas that touch each other and a thick vertical line at "
       "one point. Right: two lines that cross at the crossing of two thick axes.")
B = 1.25


@figure("g7-blw-noether", size=(FULL, 2.0), panels=3, alt=ALT)
def noether(*cs):
    for i, (c, name, prod) in enumerate(zip(cs, ("p", "q_1", "q_2"), (4, 1, 1))):
        c.view(-0.8 if i < 2 else -B, 1.7 if i < 2 else B, -B, B)
        if i:
            c.segment((0, -B), (0, B), color="series2", width=1.6)
        if i == 2:
            c.segment((-B, 0), (B, 0), color="series2", width=1.6)
        for k, col in ((1, "series1"), (2, "ink")):
            c.path(np.column_stack(CURVES[k][i]), color=col, width=style.CURVE)
        c.point((0, 0), color="ink", r=2.2)
        c.label((0, 0), name, pos="left" if i < 2 else 157, gap=5)
        m = 2 if i == 0 else 1
        assert m * m == prod
        c.caption = f"${m} \\cdot {m} = {prod}$"
