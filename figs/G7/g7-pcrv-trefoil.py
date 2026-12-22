"""G7, Chapter 6, fig:pcrv-trefoil. The curve (x^2 + y^2)^2 + 3x^2 y = y^3 with its three tangent lines at the origin.

The polar equation is r = sin^3 - 3 cos^2 sin = -sin(3 theta). The lowest part 3x^2 y - y^3 is 0 on the lines y = 0,
y = sqrt(3) x and y = -sqrt(3) x.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

th = np.linspace(0, np.pi, 241)
r = -np.sin(3 * th)
x, y = r * np.cos(th), r * np.sin(th)
assert np.allclose((x**2 + y**2)**2 + 3 * x**2 * y, y**3)
SLOPES = [0, np.sqrt(3), -np.sqrt(3)]
assert all(abs(3 * m - m**3) < 1e-9 for m in SLOPES)

ALT = "A curve with three loops that meet in one point. Three dashed lines through this point are tangent to the loops."


@figure("g7-pcrv-trefoil", size=(FULL * 0.55, 2.3), alt=ALT)
def trefoil(c):
    c.view(-1.45, 1.75, -1.2, 1.15)
    for m in SLOPES:
        c.line((0, 0), (1, m), color="ink", width=0.8, dash="dashed")
    c.path(np.column_stack([x, y]), color="accent", width=style.CURVE)
    c.point((0, 0), color="ink")
    c.label((1.35, 0), "y = 0", pos="above")
