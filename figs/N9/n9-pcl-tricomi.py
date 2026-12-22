"""N9, Chapter 1, fig:pcl-tricomi. The regions and the characteristics of y u_xx + u_yy = 0.

For y < 0 the characteristics are x = x0 + s (2/3)(-y)^(3/2) with s = 1 or -1, so dx/dy = -s sqrt(-y). The program
checks the slope of each drawn curve at several points by differences, that y (dy/dx)^2 + 1 = 0 there, and the sign of
b^2 - ac = -y on both sides of the line y = 0.
"""

import math

from mhb.figlib import WIDE, figure

LOW = -1.7
STARTS = [-3 + 0.75 * i for i in range(9)]


def x_of(y, x0, s):
    return x0 + s * 2 / 3 * (-y) ** 1.5


for start in STARTS:
    for sign in (1, -1):
        for yy in (-0.2, -0.6, -1.0, -1.5):
            d = 1e-5
            slope = (x_of(yy + d, start, sign) - x_of(yy - d, start, sign)) / (2 * d)
            assert abs(slope + sign * math.sqrt(-yy)) < 1e-8
            assert abs(yy / slope ** 2 + 1) < 1e-7
assert -(-0.5) > 0 > -0.5      # b^2 - ac = -y: hyperbolic at y = -1/2, elliptic at y = 1/2

ALT = ("The plane with a horizontal line y = 0. The half above is shaded and named elliptic. In the half below, named "
       "hyperbolic, two families of curves, solid and dashed, leave the line vertically from equally spaced points, "
       "bend to the left and to the right, and cross each other.")


@figure("n9-pcl-tricomi", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def tricomi(c):
    c.view(-3.6, 4.0, LOW - 0.05, 1.15)
    c.region([(-3.5, 0), (3.5, 0), (3.5, 1.0), (-3.5, 1.0)], color="muted", k=0.88)
    ys = [LOW * (i / 80) ** 1.5 for i in range(81)]
    for start in STARTS:
        for sign, color, dash in ((1, "series1", "solid"), (-1, "series2", "dashed")):
            pts = [(x_of(y, start, sign), y) for y in ys]
            c.curve([p for p in pts if abs(p[0]) <= 3.5], color=color, dash=dash, width=0.9)
    c.path([(-3.5, 0), (3.7, 0)], color="ink", width=0.5, arrow="->")
    c.path([(0, 0), (0, 1.1)], color="ink", width=0.5, arrow="->")
    c.label((3.7, 0), "x", pos="right", gap=2)
    c.label((0, 1.1), "y", pos="right", gap=3)
    c.text((-1.9, 0.5), "elliptic", size="footnotesize")
    c.text((1.9, 0.5), "$y > 0$", size="footnotesize")
    c.text((1.5, -1.1), "hyperbolic", size="footnotesize", halo=True)
