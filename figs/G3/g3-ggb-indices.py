"""G3, Chapter 10, fig:ggb-indices.

Four vector fields in the plane with an isolated zero at the origin: (x, y), (-y, x), (x, -y) and (x^2 - y^2, 2xy).
Each panel draws the field as short arrows of one length on a grid, the dashed unit circle, and darker arrows of the
field at eight points of the circle. Under each panel: the field and its index (def:ggb-index).

The method: the program computes the index as the winding number of the field on the unit circle, by adding the
changes of its angle over 720 steps, and checks that it is 1, 1, -1 and 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

FIELDS = [
    (lambda x, y: (x, y), r"(x, y)", 1),
    (lambda x, y: (-y, x), r"(-y, x)", 1),
    (lambda x, y: (x, -y), r"(x, -y)", -1),
    (lambda x, y: (x * x - y * y, 2 * x * y), r"(x^2 - y^2, 2xy)", 2),
]


def winding(w, n=720):
    total = 0.0
    a0 = math.atan2(*reversed(w(1.0, 0.0)))
    for i in range(1, n + 1):
        t = 2 * math.pi * i / n
        a1 = math.atan2(*reversed(w(math.cos(t), math.sin(t))))
        total += (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        a0 = a1
    return round(total / (2 * math.pi))


for w, _, index in FIELDS:
    assert winding(w) == index
ALT = ("Four square panels of small arrows around a dot at the centre, each with a dashed circle and eight darker "
       "arrows on it. First: the arrows point straight away from the centre, index 1. Second: they go around the "
       "centre counterclockwise, index 1. Third: a saddle, the arrows come in along the vertical and go out along the "
       "horizontal, index -1. Fourth: the arrows turn twice as fast as the point, index 2.")
L = 0.3


def unit(w, x, y):
    v = np.array(w(x, y), float)
    return v / np.linalg.norm(v)


@figure("g3-ggb-indices", size=(FULL, 1.75), panels=4, alt=ALT)
def indices(*axes):
    for ax, (w, name, index) in zip(axes, FIELDS):
        for x in np.arange(-1.5, 1.51, 0.5):
            for y in np.arange(-1.5, 1.51, 0.5):
                if math.hypot(x, y) < 0.2 or abs(math.hypot(x, y) - 1) < 0.1:
                    continue
                u = unit(w, x, y)
                p = np.array([x, y])
                ax.arrow(p - L / 2 * u, p + L / 2 * u, color="muted", width=0.45)
        ax.circle((0, 0), 1.0, color="ink", width=0.5, dash="dashed")
        for k in range(8):
            t = 2 * math.pi * k / 8
            p = np.array([math.cos(t), math.sin(t)])
            u = unit(w, *p)
            ax.arrow(p, p + 1.3 * L * u, color="accent", width=1.0)
        ax.point((0, 0), color="ink")
        ax.label((0, -1.9), rf"{name},\ \ I = {index}", pos="center", size="footnotesize")
