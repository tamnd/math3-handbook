"""P3, Chapter 8, fig:ldev-rates. The rate functions of four laws with the mean 1 and the variance 1.

The laws are the normal law, with I(x) = (x - 1)^2 / 2; the Poisson law with the mean 1, with
I(x) = x log x - x + 1; the exponential law with the rate 1, with I(x) = x - 1 - log x for x > 0; and the law of 2B
with B a fair coin, with I(x) = (x/2) log x + (1 - x/2) log(2 - x) on [0, 2] and infinity outside. The program
checks that each function has the value 0 and the second derivative 1 at x = 1 (by a central difference), so the
four agree to the second order there.
"""

import math

from mhb.figlib import FULL, figure


def normal(x):
    return (x - 1) ** 2 / 2


def poisson(x):
    return 1.0 if x == 0 else x * math.log(x) - x + 1


def expo(x):
    return x - 1 - math.log(x)


def twopoint(x):
    a = 0.0 if x == 0 else (x / 2) * math.log(x)
    b = 0.0 if x == 2 else (1 - x / 2) * math.log(2 - x)
    return a + b


LAWS = ((normal, "series1", r"\text{normal}"), (poisson, "series2", r"\text{Poisson}"),
        (expo, "series3", r"\text{exponential}"), (twopoint, "series4", r"\text{two values}"))
H = 1e-4
for f, _, _ in LAWS:
    assert abs(f(1)) < 1e-12
    assert abs((f(1 + H) - 2 * f(1) + f(1 - H)) / H ** 2 - 1) < 1e-3
assert abs(twopoint(0) - math.log(2)) < 1e-12 and abs(twopoint(2) - math.log(2)) < 1e-12

YMAX = 1.5
ALT = ("Four convex curves, each 0 at x = 1, that touch there with the same curvature. The normal curve is a "
       "parabola. The exponential curve rises steeply near x = 0 and slowly for large x. The Poisson curve starts "
       "at 1 for x = 0. The curve of the two values lives on [0, 2] and ends at log 2 at both ends.")


def pts(f, x0, x1):
    out = []
    for i in range(301):
        x = x0 + (x1 - x0) * i / 300
        y = f(x)
        if y <= YMAX:
            out.append((x, y))
    return out


@figure("p3-ldev-rates", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def rates(c):
    c.axes(0, 3.4, 0, 1.6, xlabel="x", ylabel="I(x)", xticks=[1, 2, 3], yticks=[0.5, 1, 1.5], origin=(0, 0),
           over=0.1)
    for f, col, name in LAWS:
        x0 = 0.02 if f is expo else 0
        x1 = 2 if f is twopoint else 3.2
        c.curve(pts(f, x0, x1), color=col, width=1.0)
    c.point((0, twopoint(0)), color="series4", r=1.3)
    c.point((2, twopoint(2)), color="series4", r=1.3)
    c.label((2.75, normal(2.75)), LAWS[0][2], pos="left", size="footnotesize", color="series1")
    c.label((3.2, poisson(3.2)), LAWS[1][2], pos="right", size="footnotesize", color="series2")
    c.label((3.2, expo(3.2)), LAWS[2][2], pos="right", size="footnotesize", color="series3")
    c.label((2, twopoint(2)), LAWS[3][2], pos="left", size="footnotesize", color="series4")
