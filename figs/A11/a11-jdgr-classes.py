"""A11, Chapter 3, fig:jdgr-classes. The fibres of the trace on SL_2, in a real slice.

For g in SL_2 with the rows (a, b) and (c, d), put t = a + d and x = (a - d) / 2. Then det g = 1 says
x^2 + bc = t^2 / 4 - 1, so the fibre {tr = t} is the quadric x^2 + bc = t^2 / 4 - 1 in the coordinates (x, b, c).
The picture shows the real points with b = z and c = -z, where the equation is x^2 - z^2 = t^2 / 4 - 1, for the
three values 0.8, 0 and -0.8 of the right side. The program checks the identity on sample matrices of determinant 1,
and it checks that the points drawn satisfy their equations.
"""

import math

from mhb.figlib import FULL, figure

for a, b, c in [(2.0, 3.0, 0.5), (-1.5, 0.25, 2.0), (1.0, 0.0, 7.0)]:
    d = (1 + b * c) / a
    assert math.isclose(a * d - b * c, 1.0)
    t, x = a + d, (a - d) / 2
    assert math.isclose(x * x + b * c, t * t / 4 - 1)

LEVEL = 0.8
ZS = [-1.6 + 3.2 * i / 60 for i in range(61)]
RIGHT = [(math.sqrt(LEVEL + z * z), z) for z in ZS]
LEFT = [(-x, z) for x, z in RIGHT]
TOP = [(z, math.sqrt(LEVEL + z * z)) for z in ZS]
BOTTOM = [(x, -z) for x, z in TOP]
for x, z in RIGHT + LEFT:
    assert math.isclose(x * x - z * z, LEVEL)
for x, z in TOP + BOTTOM:
    assert math.isclose(x * x - z * z, -LEVEL)
R = 1.75

ALT = ("A plane with the coordinate x horizontal and z vertical, without drawn axes. Two crossing lines x = z and x = -z, drawn in the "
       "accent color and labelled C(u), meet at a dot labelled 1 at the origin. A hyperbola with a left and a right "
       "branch is labelled t^2 > 4. A hyperbola with an upper and a lower branch is labelled t^2 < 4.")


@figure("a11-jdgr-classes", size=(FULL * 0.55, 2.6), alt=ALT)
def classes(c):
    for pts in (RIGHT, LEFT, TOP, BOTTOM):
        c.path(pts, color="ink", width=1.0)
    c.segment((-R, -R), (R, R), color="accent", width=1.2)
    c.segment((-R, R), (R, -R), color="accent", width=1.2)
    c.point((0, 0), r=2.2)
    c.label((0, 0), "1", pos="right", gap=6)
    c.label((R, R), "C(u)", pos="right", gap=4, color="accent")
    c.label(RIGHT[30], "t^2 > 4", pos="right", gap=5)
    c.label(TOP[45], "t^2 < 4", pos="above left", gap=4)
