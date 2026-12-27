"""G16, Chapter 10, fig:nsqz-sphere-in-ball. A scheme of Gromov's proof: the bent sphere through the center.

The drawing is a scheme. The program asserts that the drawn curve passes through the center, that it meets the
boundary of the ball in two points, and that it goes from the lower to the upper side of the rectangle.
"""

import math

import numpy as np

from mhb.figlib import figure

CENTER, R = np.array([2.6, 1.0]), 0.72
bend = lambda y: 0.42 * np.sin(math.pi * (y - 1.0)) * np.exp(-((y - 1.0) / 0.8)**2)
y = np.linspace(0, 2, 401)
curve = np.stack([CENTER[0] + bend(y), y], axis=-1)
dist = np.linalg.norm(curve - CENTER, axis=1)
assert np.isclose(dist.min(), 0, atol=1e-9)
inside = dist < R
assert np.count_nonzero(np.diff(inside.astype(int))) == 2 and not inside[0] and not inside[-1]
part = (curve[inside] - CENTER) / R

ALT = ("Two panels. On the left a rectangle with six thin gray vertical lines, a blue circle in it, and an orange curve "
       "from the lower to the upper side through the center of the circle. On the right the blue circle in a larger size with "
       "the part of the orange curve in it. A dot marks the center.")


@figure("g16-nsqz-sphere-in-ball", size=(5.0, 2.2), panels=2, share=False, ratios=(1.9, 1), alt=ALT)
def draw(a, b):
    for x in (0.5, 1.0, 1.5, 3.8, 4.3, 4.8):
        a.path([(x, 0), (x, 2)], color="light", width=0.6)
    a.circle(CENTER, R, color="series1", width=1.2)
    a.path([(0, 0), (5.3, 0), (5.3, 2), (0, 2)], closed=True, color="ink", width=0.8)
    a.path(curve, color="series2", width=1.5)
    a.point(CENTER, color="ink", r=2.0)
    a.label((0, 1), "S^2", pos="left")
    a.label((2.65, 0), r"T^{2n-2}", pos="below")
    a.view(-0.75, 5.4, -0.5, 2.1)
    b.circle((0, 0), 1, color="series1", width=1.2)
    b.path(part, color="series2", width=1.5)
    b.point((0, 0), "0", pos="right", color="ink", r=2.0)
    b.view(-1.1, 1.1, -1.1, 1.1)
