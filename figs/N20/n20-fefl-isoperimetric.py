"""N20, Chapter 9, fig:fefl-isoperimetric. Two circles of the radius 0.3 at the distance 4, with a cone and with two discs as filling.

The program checks the two areas 3.81 and 0.57, and that the lines of the cone touch the ellipses.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R, HALF, FLAT = 0.3, 2.0, 0.09
assert np.isclose(2 * math.pi * R * math.hypot(R, HALF), 3.81, atol=5e-3) and np.isclose(2 * math.pi * R**2, 0.57, atol=5e-3)
A = np.linspace(0, 2 * math.pi, 145)


def ellipse(x):
    return np.stack([x + FLAT * np.cos(A), R * np.sin(A)], axis=1)


# The line from 0 touches the ellipse around (HALF, 0) at (HALF + FLAT cos t, R sin t) with cos t = -FLAT / HALF.
T = math.acos(-FLAT / HALF)
TOUCH = (HALF + FLAT * math.cos(T), R * math.sin(T))
slopes = np.abs(ellipse(HALF)[:, 1] / ellipse(HALF)[:, 0])
assert slopes.max() <= TOUCH[1] / TOUCH[0] + 1e-12 and np.isclose(slopes.max(), TOUCH[1] / TOUCH[0], atol=1e-4)
ALT = ("Two panels, one above the other. (a) Two small circles far apart, seen from the side as narrow ellipses. Lines from the point halfway between "
       "them touch both circles and form a double cone, which is shaded. (b) The same circles, each filled by a shaded disc, and "
       "nothing between them.")


@figure("n20-fefl-isoperimetric", size=(FULL * 0.95, 2.1), panels=2, cols=1, share=True, alt=ALT)
def draw(one, two):
    for sign in (-1, 1):
        one.region([(0, 0), (sign * TOUCH[0], TOUCH[1]), (sign * HALF, 0), (sign * TOUCH[0], -TOUCH[1])], color="series1", k=0.85)
        one.region(ellipse(sign * HALF), color="series1", k=0.85)
        for up in (-1, 1):
            one.segment((0, 0), (sign * TOUCH[0], up * TOUCH[1]), color="series1", width=0.9)
        two.region(ellipse(sign * HALF), color="series1", k=0.75)
        for c in (one, two):
            c.path(ellipse(sign * HALF), closed=True, color="series2", width=1.5)
    one.point((0, 0), r=1.7)
    one.label((0, 0), "a", pos="above", gap=4)
