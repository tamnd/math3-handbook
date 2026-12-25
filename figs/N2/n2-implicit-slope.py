"""N2, Chapter 8, fig:inv-implicit-slope.

The curve x^2 y + y^3 = 2. For each x the equation has exactly one solution y = phi(x), because y^3 + x^2 y is an
increasing function of y. At (1, 1) the gradient of F(x, y) = x^2 y + y^3 is (F_x, F_y) = (2xy, x^2 + 3y^2) = (2, 4),
normal to the curve, and the tangent line has the slope -F_x/F_y = -1/2. A slope triangle with run 1 and rise -1/2
is drawn on the tangent line.

The method: the program solves for phi(x) by bisection on a grid, checks that phi(1) = 1, and checks the slope
(phi(1 + h) - phi(1 - h))/(2h) = -1/2 to 1e-6.
"""

import numpy as np

from mhb.figlib import figure

F = lambda x, y: x * x * y + y ** 3


def phi(x):
    lo, hi = 0.0, 2.0
    assert F(x, lo) < 2 < F(x, hi)
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if F(x, mid) < 2 else (lo, mid)
    return (lo + hi) / 2


assert abs(phi(1) - 1) < 1e-12
h = 1e-4
assert abs((phi(1 + h) - phi(1 - h)) / (2 * h) + 0.5) < 1e-6
xs = np.linspace(-3, 3, 121)
curve = [(x, phi(x)) for x in xs]

ALT = ("A bell-shaped curve with its top at (0, 1.26) above the x-axis. At the point (1, 1) a tangent line with "
       "slope minus one half, a small dashed slope triangle above it, and an arrow, the gradient, pointing up and to "
       "the right, at a right angle to the tangent.")


@figure("n2-implicit-slope", size=(3.6, 2.3), alt=ALT)
def implicit_slope(a):
    a.view(-3, 3, -0.2, 2.2)
    a.axes(-3, 3, -0.2, 2.2, xticks=(-2, -1, 1, 2), yticks=(1,))
    a.path(curve, color="ink", width=1.1)
    a.segment((-0.2, 1.6), (2.6, 0.2), color="accent", width=0.8)
    a.segment((1, 1), (2, 1), color="muted", width=0.5, dash="dashed")
    a.segment((2, 1), (2, 0.5), color="muted", width=0.5, dash="dashed")
    a.label((1.5, 1), "1", pos="above", size="footnotesize", math=True)
    a.label((2, 0.75), r"-\tfrac12", pos="right", size="footnotesize")
    a.arrow((1, 1), (1 + 0.25, 1 + 0.5), color="accent", width=0.8)
    a.label((1.25, 1.5), r"\nabla F", pos="right", color="accent")
    a.right_angle((1, 1), (1.2, 0.9), (1.1, 1.2))
    a.point((1, 1), "(1, 1)", pos="below left")
