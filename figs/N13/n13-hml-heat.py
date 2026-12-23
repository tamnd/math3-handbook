"""N13, Chapter 6, fig:hml-heat. The modulus of m = xi_1^2/(xi_1^2 + i xi_2).

|m| = (1 + (xi_2/xi_1^2)^2)^{-1/2}. So |m| > L is the set |xi_2| < c xi_1^2 with c = (L^{-2} - 1)^{1/2}, between two
parabolas. The dashed curve is xi_2 = xi_1^2, where |m| = 0.707.
"""

import math

from mhb.figlib import FULL, figure

BX, BY = 2.0, 3.0
LEVELS = (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.97)


def m(x, y):
    return x * x / complex(x * x, y)


def bound(level):
    return math.sqrt(level ** -2 - 1)


for v in LEVELS:
    for x in (0.2, 0.5, 1.4):
        assert abs(abs(m(x, bound(v) * x * x)) - v) < 1e-12
for t in (0.5, 3):
    assert abs(m(t * 0.7, t * t * 0.9) - m(0.7, 0.9)) < 1e-12
assert round(abs(m(1.3, 1.69)), 3) == 0.707
# d/dxi_1 at (t, t^2) is 1/t times its value at (1, 1), which has modulus 1
h = 1e-5
for t in (1, 4):
    assert abs(abs((m(t + h, t * t) - m(t - h, t * t)) / (2 * h)) - 1 / t) < 1e-6

ALT = ("A shaded plane. The regions between a parabola that opens upward and its mirror image are nested around the "
       "horizontal axis, and they are darker near this axis. Near the vertical axis the plane is white. A dashed parabola "
       "is marked.")


def side(c, s, n=60):
    top = [(s * BX * k / n, min(BY, c * (BX * k / n) ** 2)) for k in range(n + 1)]
    return top + [(x, -y) for x, y in reversed(top)]


@figure("n13-hml-heat", size=(FULL * 0.62, 2.5), aspect="auto", alt=ALT)
def heat(c):
    for v in LEVELS:
        for s in (1, -1):
            c.region(side(bound(v), s), color="accent", k=round(0.95 - 0.65 * v, 3))
    c.axes(-BX, BX, -BY, BY, xlabel=r"\xi_1", ylabel=r"\xi_2", xticks=[-1, 1], yticks=[-2, 2], over=0.22, zero="")
    e = math.sqrt(BY)
    c.function(lambda x: x * x, -e, e, n=120, color="ink", width=0.9, dash="dashed")
