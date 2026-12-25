"""G3, Chapter 11, fig:msf-helicoid.

The helicoid x(u, v) = (v cos u, v sin u, u/4) for 0 <= u <= 4 pi and |v| <= 1.2, with the rulings u = k pi/4 and the
two helices v = 0.6 and v = 1.2.

The method: the surface is drawn as shaded faces in the order of depth. The program checks H = 0 by central
differences at a few points, and that each ruling meets the axis at a right angle: x_v = (cos u, sin u, 0) is
orthogonal to the axis direction (0, 0, 1).
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from msfkit import mean_curvature
from mhb.figlib import figure


def hel(u, v):
    return np.array([v * math.cos(u), v * math.sin(u), u / 4])


for u, v in ((0.3, -1.0), (2.0, 0.4), (7.5, 1.1), (11.0, -0.2)):
    assert abs(mean_curvature(hel, u, v)) < 1e-5
    assert abs(partials(hel, u, v)[1][2]) < 1e-9
ALT = ("A spiral ramp around a vertical axis making two full turns. Straight horizontal lines through the axis lie on "
       "it, and two spirals at different distances from the axis are drawn on it.")


@figure("g3-msf-helicoid", size=(3.6, 2.8), view=(-60, 20), alt=ALT)
def helicoid(ax):
    s = Scene(ax)
    s.surface(grid(hel, 0, 4 * math.pi, -1.2, 1.2, 96, 12), color="accent", edge="accent", width=0.04,
              k=(0.2, 0.85))
    for k in range(17):
        u = k * math.pi / 4
        s.curve([hel(u, v) for v in np.linspace(-1.2, 1.2, 25)], color="ink", width=0.5, bias=0.1)
    for v in (0.6, 1.2):
        s.curve([hel(u, v) for u in np.linspace(0, 4 * math.pi, 241)], color="ink", width=1.0, bias=0.1)
    s.draw()
