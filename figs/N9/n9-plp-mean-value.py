"""N9, Chapter 3, fig:plp-mean-value. The harmonic function u = e^x cos y and a circle.

The level curves are x = log(c/cos y). The circle has the center (0.3, 0.4) and the radius 1. The program checks that
the mean of 64 equally spaced values on the circle is u(0.3, 0.4) = 1.2433 up to 1e-10.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
CX, CY = 0.3, 0.4
LEVELS = (0.4, 0.8, 1.2433, 2, 3)


def u(x, y):
    return math.exp(x) * math.cos(y)


def on_circle(t):
    return u(CX + math.cos(t), CY + math.sin(t))


MEAN = sum(on_circle(2 * PI * k / 64) for k in range(64)) / 64
assert abs(MEAN - u(CX, CY)) < 1e-10 and round(MEAN, 4) == 1.2433
X0, X1, Y0, Y1 = -1.15, 1.65, -0.85, 1.55

ALT = ("Two panels. Left: five curves of equal value of e^x cos y, open to the right, with the values 0.4, 0.8, 1.2433, "
       "2 and 3, and a circle with a marked center on the curve 1.2433. Right: the values along the circle against "
       "the angle from 0 to 2 pi, a wave with a peak above 3 near the angle 0 and a low part near 0.2, with a dashed "
       "horizontal line at the mean 1.2433.")


@figure("n9-plp-mean-value", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def mean_value(left, right):
    left.view(X0, X1, Y0, Y1)
    left.path([(X0, 0), (X1, 0)], color="muted", width=0.4, arrow="->")
    left.path([(0, Y0), (0, Y1)], color="muted", width=0.4, arrow="->")
    left.label((X1, 0), "x", pos="right", size="scriptsize")
    left.label((0, Y1), "y", pos="above", size="scriptsize")
    for level in LEVELS:
        ys = [Y0 + (Y1 - Y0) * i / 200 for i in range(201)]
        pts = [(math.log(level / math.cos(y)), y) for y in ys]
        assert all(abs(u(*p) - level) < 1e-10 for p in pts)
        main = level == 1.2433
        left.path([p for p in pts if p[0] <= X1 - 0.02], color="series2" if main else "series1",
                  width=1.0 if main else 0.6)
        left.label((math.log(level / math.cos(-0.72)), -0.72), "1.24" if main else f"{level}", pos="center",
                   size="tiny", halo=True)
    left.circle((CX, CY), 1, color="ink", width=1.0)
    left.point((CX, CY), color="ink")
    left.caption = "curves of equal value"
    s = 1.35                                     # one unit of the angle against one unit of the value
    right.axes(0, 2 * PI / s, 0, 3.6, xlabel=r"\theta", ylabel="", xticks=[PI / s, 2 * PI / s],
               xticklabels=[r"\pi", r"2\pi"], yticks=[1, 2, 3], over=0.25)
    right.segment((0, MEAN), (2 * PI / s, MEAN), color="series2", width=0.8, dash="dashed")
    right.function(lambda x: on_circle(s * x), 0, 2 * PI / s, n=300, color="ink", width=1.0)
    right.label((PI / s, MEAN), "1.2433", pos="above", size="scriptsize", color="series2", gap=3)
    right.caption = "values along the circle"
