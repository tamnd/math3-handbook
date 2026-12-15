"""N1, Chapter 17, fig:ode-non-uniqueness. Many solutions of y' = 3 y^(2/3) with y(0) = 0.

For c >= 0 the function y_c is 0 on (-inf, c] and (x - c)^3 on [c, inf); for x < 0 the figure also draws x^3,
which with y_0 on x >= 0 is a solution through the origin too. All of them, and the zero function, solve
y' = 3 y^(2/3) with y(0) = 0 (ex:ode-non-unique). The method: the program checks the equation for each y_c at
sampled points, with the real cube root, and checks that the one-sided derivatives at x = c are both 0, so the
glued function is differentiable there.
"""

import math

from mhb.figlib import WIDE, figure, style

CS = (0, 0.5, 1, 1.5)


def cbrt(t):
    return math.copysign(abs(t) ** (1 / 3), t)


def yc(c):
    return lambda x: 0.0 if x <= c else (x - c) ** 3


for c in CS:
    f = yc(c)
    for k in range(-15, 31):
        x = k / 10
        d = 1e-6
        deriv = 0.0 if x <= c else 3 * (x - c) ** 2
        assert abs(deriv - 3 * cbrt(f(x)) ** 2) < 1e-9
    assert abs((f(c + 1e-6) - f(c)) / 1e-6) < 1e-9 and f(c - 1e-6) == 0
for k in range(-15, 0):
    x = k / 10
    assert abs(3 * x * x - 3 * cbrt(x ** 3) ** 2) < 1e-12

ALT = ("The x-axis is drawn as a solution. From the points x = 0, 1/2, 1 and 3/2 on it, four copies of the cubic "
       "curve leave the axis and rise to the right. To the left of the origin the curve x^3 falls below the axis.")


@figure("n1-non-uniqueness", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def non_uniqueness(c):
    x0, x1, y0, y1 = -1.5, 3, -2.5, 4
    c.view(x0, x1 + 0.3, y0, y1 + 0.3)
    c.axes(x0, x1, y0, y1, xlabel="x", ylabel="y", xticks=[-1, 0.5, 1, 1.5, 2, 2.5],
           xticklabels=["-1", r"\tfrac12", "1", r"\tfrac32", "2", r"\tfrac52"], yticks=[-2, -1, 1, 2, 3])
    c.segment((x0, 0), (x1, 0), color="accent", width=style.CURVE)
    c.function(lambda x: x ** 3, x0, 0, n=100, color="ink", width=style.VECTOR, dash="dashed")
    for cc in CS:
        top = min(x1, cc + y1 ** (1 / 3))
        c.function(lambda x, cc=cc: (x - cc) ** 3, cc, top, n=100, color="ink", width=style.VECTOR)
        c.point((cc, 0), r=1.6, color="accent")
