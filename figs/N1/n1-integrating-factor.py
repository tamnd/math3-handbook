"""N1, Chapter 17, fig:ode-integrating-factor. Solutions of y' + y = sin x close in on the periodic one.

By thm:linear-first-order with the integrating factor e^x, the solution with y(0) = y0 is
y(x) = (sin x - cos x)/2 + (y0 + 1/2) e^(-x). The figure draws it for y0 = -2, -1, 0, 1, 2 on [0, 12] and the
periodic solution (sin x - cos x)/2 in colour. The method: the program checks the formula against the equation
with a central difference, checks y(0) = y0, and checks that at x = 12 every curve is within 3e-5 of the
periodic one (the gap is |y0 + 1/2| e^(-12) <= 2.5 e^(-12) = 1.5e-5).
"""

import math

from mhb.figlib import WIDE, figure, style

Y0S = (-2, -1, 0, 1, 2)


def per(x):
    return (math.sin(x) - math.cos(x)) / 2


def sol(y0):
    return lambda x: per(x) + (y0 + 0.5) * math.exp(-x)


for y0 in Y0S:
    f = sol(y0)
    assert abs(f(0) - y0) < 1e-15
    for k in range(1, 120):
        x, d = k / 10, 1e-5
        assert abs((f(x + d) - f(x - d)) / (2 * d) + f(x) - math.sin(x)) < 1e-7
    assert abs(f(12) - per(12)) < 3e-5
assert abs(max(abs(per(k / 100)) for k in range(1200)) - 1 / math.sqrt(2)) < 1e-4

ALT = ("Five curves start at heights -2, -1, 0, 1 and 2 on the y-axis. Within about x = 4 they all merge into "
       "one wave of height 0.71, the periodic solution (sin x - cos x)/2, and follow it to x = 12.")


@figure("n1-integrating-factor", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def integrating_factor(c):
    x0, x1, y0, y1 = 0, 12, -2.1, 2.1
    c.axes(x0, x1, y0, y1, xlabel="x", ylabel="y", xticks=[2, 4, 6, 8, 10], yticks=[-2, -1, 1, 2])
    for y in Y0S:
        c.function(sol(y), x0, x1, n=300, color="ink", width=style.VECTOR)
    c.function(per, x0, x1, n=300, color="accent", width=style.CURVE)
