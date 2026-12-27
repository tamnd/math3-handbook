"""G16, Chapter 5, fig:momt-ax-b. The coadjoint orbits of the group of the maps x -> rx + s with r > 0.

(r, s) . (a, b) = (a + (s/r) b, b/r). The program asserts the field (0, -b) of the scaling r = e^t, that a group element
maps the first rectangle onto the second one, and the same area for db da / b.
"""

import math

import numpy as np

from mhb.figlib import figure, style


def act(r, s, p):
    return np.array([p[0] + s / r * p[1], p[1] / r])


for p in ((0.3, 1.1), (-1.0, -0.7), (2.0, 0.0)):
    e = 1e-6
    assert np.allclose((act(math.exp(e), 0, p) - act(math.exp(-e), 0, p)) / (2 * e), (0, -p[1]))
    assert np.allclose(act(2, 3, act(0.5, -1, p)), act(1.0, 2 * -1 + 3, p))      # the product (2, 3)(1/2, -1)

BOXES = ((-2.1, 1.0, 1.0, 2.0), (-0.45, 1.0, 0.5, 1.0), (1.5, 0.5, 0.5, 2.0))      # a, width, b from, b to
for a, w, lo, hi in BOXES:
    assert math.isclose(w * math.log(hi / lo), math.log(2))
assert np.allclose(act(2, 0, (-2.1, 2.0)), (-2.1, 1.0)) and np.allclose(act(2, 0, (-2.1, 1.0)), (-2.1, 0.5))

ALT = ("A plane with a horizontal axis a and a vertical axis b. On the horizontal axis there is a row of dots. In "
       "both half-planes vertical arrows point to the horizontal axis, and they are shorter near it. Three shaded "
       "rectangles of different shapes lie in the upper half-plane.")


@figure("g16-momt-ax-b", size=(3.6, 2.8), alt=ALT)
def draw(c):
    for a, w, lo, hi in BOXES:
        c.region([(a, lo), (a + w, lo), (a + w, hi), (a, hi)], color="series2", k=0.65, edge="series2")
    c.path([(-2.5, 0), (2.6, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -1.9), (0, 2.45)], color="ink", width=style.AXIS, arrow="->")
    c.label((2.6, 0), "a", pos="below")
    c.label((0, 2.45), "b", pos="right")
    for x in np.arange(-2.25, 2.3, 0.5):
        for b in (0.45, 0.95, 1.6, -0.45, -0.95, -1.6):
            c.path([(x, b), (x, b - 0.27 * b)], color="series1", width=style.VECTOR, arrow="->")
    for x in np.arange(-2.25, 2.3, 0.5):
        c.point((x, 0), color="series5", r=1.8)
