"""N1, Chapter 10, fig:ri-mean-value-integral. A rectangle with the same area as the region under the graph.

The function f(x) = 1 + x - 0.3 x^2 on [0, 3] has the integral 4.8, so its mean value is 4.8 / 3 = 1.6. The dashed
rectangle of height 1.6 over [0, 3] has the area 4.8. The graph meets the height 1.6 at the two points
c = (1 -+ sqrt(0.28)) / 0.6, about 0.785 and 2.549, where f(c) is the mean value. The program checks the integral
with fractions and the two points.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure, style


def f(x):
    return 1 + x - 0.3 * x * x


INT = 3 + Fr(9, 2) - Fr(3, 10) * 9
assert INT == Fr(24, 5) and INT / 3 == Fr(8, 5)
C1, C2 = (1 - math.sqrt(0.28)) / 0.6, (1 + math.sqrt(0.28)) / 0.6
assert abs(f(C1) - 1.6) < 1e-12 and abs(f(C2) - 1.6) < 1e-12 and abs(C1 - 0.7848) < 1e-3


@figure("n1-mean-value-integral", size=(WIDE, 2.0), aspect="auto", alt="The region under a hump-shaped curve over [a, b] is shaded, and a dashed rectangle over the same base has the same area. The curve crosses the top of the rectangle at two points c1 and c2.")
def mean_value(c):
    c.axes(0, 3.3, 0, 2.1, xlabel="x", ylabel="y", xticks=[0, C1, C2, 3], xticklabels=[r"$a$", r"$c_1$", r"$c_2$", r"$b$"], yticks=[1.6], yticklabels=[r"$\mu$"])
    xs = [3 * i / 200 for i in range(201)]
    c.region([(0, 0)] + [(x, f(x)) for x in xs] + [(3, 0)], k=0.75)
    c.polygon([(0, 0), (3, 0), (3, 1.6), (0, 1.6)], color="ink", width=style.CTRL, dash="dashed")
    for x in (C1, C2):
        c.segment((x, 0), (x, 1.6), color="muted", width=style.CONSTR, dash="dotted")
        c.point((x, 1.6), r=1.6)
    c.function(f, 0, 3.1)
