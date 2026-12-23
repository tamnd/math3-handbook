"""G9, Chapter 9, fig:hcob-basis. The attaching spheres of two handles before and after a slide.

S1 is the circle of radius 0.72 around (0, 0) and S2 the circle of radius 0.5 around (2.35, 0). The new curve S1' is S1 and the circle of radius
0.74 around the centre of S2, joined by a tube of width 0.2. The program checks with winding numbers that S1' runs once around the
centre of each circle in the positive sense, and that it does not meet S2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R1, R2, COPY, W, X2 = 0.72, 0.5, 0.74, 0.1, 2.35


def arc(c, r, a, b, n=61):
    t = np.linspace(a, b, n)
    return np.stack([c + r * np.cos(t), r * np.sin(t)], axis=1)


u, v = math.asin(W / R1), math.asin(W / COPY)
JOINED = np.concatenate([arc(0, R1, u, 2 * math.pi - u), arc(X2, COPY, -math.pi + v, math.pi - v)])


def winding(curve, c):
    z = curve[:, 0] - c + 1j * curve[:, 1]
    return round(float(np.angle(np.roll(z, -1) / z).sum() / (2 * math.pi)))


assert winding(JOINED, 0) == 1 and winding(JOINED, X2) == 1
assert np.hypot(JOINED[:, 0] - X2, JOINED[:, 1]).min() > R2 + 0.2

ALT = ("Two panels. In the first two separate circles S1 and S2 with arrows in the same sense. In the second a curve S1' goes around "
       "the place of S1, through a narrow tube to the right and around the circle S2.")


def mark(ax, pts, k, colour, width):
    ax.path(pts[k:k + 3], color=colour, width=width, arrow="->")


def draw(ax, step):
    ax.view(-0.95, 3.35, -1.0, 1.12)
    ax.region([(-0.92, -0.97), (3.32, -0.97), (3.32, 1.09), (-0.92, 1.09)], color="muted", k=0.93)
    two = arc(X2, R2, 0, 2 * math.pi, 121)
    ax.path(two, color="series1", width=1.4, closed=True)
    mark(ax, two, 60, "series1", 1.4)
    if step == 0:
        one = arc(0, R1, 0, 2 * math.pi, 121)
        ax.path(one, color="series2", width=1.4, closed=True)
        mark(ax, one, 60, "series2", 1.4)
        ax.label((-0.0, 0), "S_1", pos="center", color="series2")
    else:
        ax.path(JOINED, color="series2", width=1.4, closed=True)
        mark(ax, JOINED, 30, "series2", 1.4)
        mark(ax, JOINED, 61 + 38, "series2", 1.4)
        ax.label((0, 0), "S_1'", pos="center", color="series2")
    ax.label((X2, 0), "S_2", pos="center", color="series1")


@figure("g9-hcob-basis", size=(FULL, 1.4), panels=2, share=True, alt=ALT)
def basis(a, b):
    draw(a, 0)
    draw(b, 1)
