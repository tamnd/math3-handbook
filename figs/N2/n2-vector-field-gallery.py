"""N2, Chapter 12, fig:li-gallery.

Four vector fields of the plane on the grid {-2, -1, ..., 2}^2: (a) the constant field (1, 0.5), (b) the radial
field (x, y), (c) the rotation field (-y, x), (d) the field (x, -y). Each arrow is the vector F(p) times 0.35, drawn
from p, so the lengths compare within a panel and across the panels.

The method: the program checks the defining properties that the text uses. The radial field is parallel to p, the
rotation field is orthogonal to p with the same length, and (x, -y) is the gradient of (x^2 - y^2)/2.
"""

import numpy as np

from mhb.figlib import FULL, figure

S = 0.35
GRID = [(x, y) for x in np.arange(-2, 2.01, 1.0) for y in np.arange(-2, 2.01, 1.0)]
FIELDS = [
    (lambda x, y: (1.0, 0.5), r"(1, \tfrac12)"),
    (lambda x, y: (x, y), r"(x, y)"),
    (lambda x, y: (-y, x), r"(-y, x)"),
    (lambda x, y: (x, -y), r"(x, -y)"),
]
for x, y in GRID:
    assert abs(x * FIELDS[1][0](x, y)[1] - y * FIELDS[1][0](x, y)[0]) < 1e-12
    r = FIELDS[2][0](x, y)
    assert abs(r[0] * x + r[1] * y) < 1e-12 and abs(r[0] ** 2 + r[1] ** 2 - x * x - y * y) < 1e-12
    h = 1e-6
    phi = lambda u, v: (u * u - v * v) / 2
    gx = (phi(x + h, y) - phi(x - h, y)) / (2 * h)
    gy = (phi(x, y + h) - phi(x, y - h)) / (2 * h)
    assert abs(gx - FIELDS[3][0](x, y)[0]) < 1e-6 and abs(gy - FIELDS[3][0](x, y)[1]) < 1e-6
ALT = ("Four square panels of arrows on a grid. (a) All arrows are equal and point right and a little up. (b) The "
       "arrows point away from the centre and grow with the distance. (c) The arrows go around the centre "
       "counterclockwise and grow with the distance. (d) The arrows come in along the vertical axis and go out "
       "along the horizontal axis.")


@figure("n2-vector-field-gallery", size=(FULL, 1.75), panels=4, alt=ALT)
def gallery(*cs):
    for c, (f, name) in zip(cs, FIELDS):
        c.view(-2.8, 2.8, -2.8, 2.8)
        c.segment((-2.4, 0), (2.4, 0), color="light", width=0.4)
        c.segment((0, -2.4), (0, 2.4), color="light", width=0.4)
        for x, y in GRID:
            u, v = f(x, y)
            if u * u + v * v < 1e-12:
                c.point((x, y), r=0.9, color="accent")
                continue
            c.arrow((x, y), (x + S * u, y + S * v), color="accent", width=0.7)
        c.caption = rf"$\mathbf{{F}} = {name}$"
