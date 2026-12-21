"""N8, Chapter 4, fig:fwrk-opening. Three closed curves of length 2 pi: a circle, an ellipse and a square.

The circle has radius 1. The ellipse has the semi-axes 2s and s, where s = 2 pi / 9.68845 is chosen so that its length
is 2 pi; the ellipse with the semi-axes 2 and 1 has the length 9.68845. So the semi-axes are 1.29705 and 0.64852. The
square has the side pi/2. The areas are pi = 3.14159, 2 pi s^2 = 2.64260 and pi^2/4 = 2.46740, and the ratios
4 pi A / L^2 are 1, 0.84117 and pi/4 = 0.78540. The program computes the length of the ellipse by the trapezoid rule
with 4000 points and the areas by the shoelace formula on the drawn polygons.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi
TH = np.linspace(0, 2 * PI, 4001)[:-1]


def ellipse_length(a, b):
    return float(np.mean(np.hypot(a * np.sin(TH), b * np.cos(TH)))) * 2 * PI


def shoelace(x, y):
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


S = 2 * PI / ellipse_length(2, 1)
assert round(ellipse_length(2, 1), 5) == 9.68845
A_SEMI, B_SEMI = 2 * S, S
assert (round(A_SEMI, 5), round(B_SEMI, 5)) == (1.29705, 0.64852)
assert abs(ellipse_length(A_SEMI, B_SEMI) - 2 * PI) < 1e-12
SIDE = PI / 2
SHAPES = []
x, y = np.cos(TH), np.sin(TH)
SHAPES.append((0.0, x, y, 1))
x, y = A_SEMI * np.cos(TH), B_SEMI * np.sin(TH)
SHAPES.append((3.4, x, y, 0.84117))
h = SIDE / 2
SQ = np.array([(h, -h), (h, h), (-h, h), (-h, -h)])
SHAPES.append((6.6, SQ[:, 0], SQ[:, 1], 0.78540))
AREAS = (3.14159, 2.64260, 2.46740)
for (cx, x, y, ratio), area in zip(SHAPES, AREAS):
    a = shoelace(x, y)
    assert abs(a - area) < 1e-5 and abs(4 * PI * a / (2 * PI) ** 2 - ratio) < 1e-5
assert abs(4 * SIDE - 2 * PI) < 1e-12

ALT = ("Three closed curves side by side, each of length 2 pi: a circle of radius 1, a flatter ellipse with semi-axes "
       "1.29705 and 0.64852, and a square of side pi/2. Under each shape its area and its ratio 4 pi A / L^2 are "
       "written: 3.14159 and 1 for the circle, 2.64260 and 0.84117 for the ellipse, 2.46740 and 0.78540 for the "
       "square.")


@figure("n8-fwrk-opening", size=(FULL * 0.95, 1.75), alt=ALT)
def opening(c):
    for (cx, x, y, ratio), area, col in zip(SHAPES, AREAS, ("series1", "series2", "series3")):
        text = "1" if ratio == 1 else f"{ratio:.5f}"
        c.region(np.stack([cx + x, y], axis=1), color=col, edge=col, width=1.0)
        c.label((cx, -1.25), f"A = {area:.5f}", pos="center", size="footnotesize")
        c.label((cx, -1.62), rf"4\pi A/L^2 = {text}", pos="center", size="footnotesize")
