"""G7, Chapter 7, fig:bzt-opening. The parabola y = x^2 and five circles with 4 common points, counted with multiplicity.

The point (t, t^2) lies on the circle x^2 + y^2 + d x + e y + f = 0 when t^4 + (1 + e) t^2 + d t + f = 0. The number at a
common point is the multiplicity of its root t. The program compares the polynomials with exact fractions.
"""

from collections import Counter
from fractions import Fraction as F

import numpy as np

from mhb.figlib import FULL, figure, style

# d, e, f of the circle and the roots t
CIRCLES = [
    ((0, F(-7, 2), F(9, 16)), (F(-3, 2), F(-1, 2), F(1, 2), F(3, 2))),
    ((0, -2, 0), (-1, 0, 0, 1)),
    ((0, -3, 1), (-1, -1, 1, 1)),
    ((1, F(-5, 2), F(-3, 16)), (F(-3, 2), F(1, 2), F(1, 2), F(1, 2))),
    ((0, -1, 0), (0, 0, 0, 0)),
]


def product(roots):
    p = [F(1)]
    for r in roots:
        p = [a - r * b for a, b in zip(p + [F(0)], [F(0)] + p)]
    return p


for (d, e, f), roots in CIRCLES:
    assert product(roots) == [1, 0, 1 + e, d, f]

# the place of each number, by the root
PLACE = [{F(-3, 2): "left", F(-1, 2): "below left", F(1, 2): "below right", F(3, 2): "right"},
         {-1: "left", 0: "below", 1: "right"}, {-1: "left", 1: "right"}, {F(-3, 2): "left", F(1, 2): "right"}, {0: "below"}]
ALT = ("Five pictures of a parabola and a circle, with the common points marked. The numbers at the points are 1, 1, 1, 1 "
       "in the first picture, then 1, 2, 1, then 2, 2, then 1, 3, and in the last picture one point has the number 4.")


@figure("g7-bzt-opening", size=(FULL, 1.75), panels=5, alt=ALT)
def opening(*cs):
    x = np.linspace(-1.95, 1.95, 79)
    for c, ((d, e, f), roots), place in zip(cs, CIRCLES, PLACE):
        c.view(-2.2, 2.2, -0.95, 3.8)
        c.path(np.column_stack([x, x * x]), color="ink", width=0.9)
        d, e, f = map(float, (d, e, f))
        c.circle((-d / 2, -e / 2), (d * d / 4 + e * e / 4 - f) ** 0.5, color="accent", width=style.CURVE)
        count = Counter(roots)
        assert sum(count.values()) == 4
        for t, n in count.items():
            c.point((float(t), float(t * t)), color="ink")
            c.label((float(t), float(t * t)), str(n), pos=place[t], size="footnotesize", gap=3.6)
        c.caption = "$" + " + ".join(str(count[t]) for t in sorted(count)) + "$"
