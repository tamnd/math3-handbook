"""C4, Chapter 2, fig:cvxf-conjugate. The conjugate read from lines below the graph, and the biconjugate.

(a) f(x) = e^x. The highest line of slope 2 below the graph touches it where f'(x) = 2, at x = log 2, and meets the
vertical axis at 2 - 2 log 2 = 0.6137...; so f*(2) = 2 log 2 - 2. (b) The double well g(x) = (x^2 - 1)^2 and its
biconjugate g**, the largest convex function below it: 0 on [-1, 1] and g outside. The program checks the tangent
point and the intercept, and computes g** at grid points as the largest value below g of the lines of many slopes."""

import math

import numpy as np

from mhb.figlib import FULL, figure

XT = math.log(2)
B = 2 - 2 * math.log(2)
assert abs(math.exp(XT) - 2) < 1e-15 and abs(B - 0.6137) < 1e-4
assert all(math.exp(x) >= 2 * x + B - 1e-12 for x in np.linspace(-3, 3, 6001))


def g(x):
    return (x * x - 1) ** 2


def env(x):
    return 0.0 if abs(x) <= 1 else g(x)


XS = np.linspace(-1.6, 1.6, 3201)
GS = np.array([g(x) for x in XS])
for x in (-1.5, -1.2, -0.5, 0.0, 0.7, 1.3):
    # g**(x) = sup over slopes s of (s x - g*(s)), with g*(s) = max_i (s x_i - g(x_i)) on the grid
    best = max(s * x - np.max(s * XS - GS) for s in np.linspace(-12, 12, 4801))
    assert abs(best - env(x)) < 2e-3, (x, best)

ALT = ("Two panels. (a) The exponential curve with a straight line of slope 2 that touches it at x = log 2 and "
       "crosses the vertical axis at about 0.61, marked by a dot. (b) A W-shaped curve with zeros at -1 and 1, and a "
       "thick curve under it that follows it outside [-1, 1] and runs flat along the horizontal axis between -1 and 1.")


@figure("c4-cvxf-conjugate", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def conjugate(a, b):
    a.view(-2.2, 1.6, -2.0, 4.4)
    a.axes(-2.0, 1.2, -1.8, 4.0, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[2, 3])
    a.function(lambda x: 2 * x + B, -1.2, 1.2, n=2, color="ink", width=0.7)
    a.function(math.exp, -2.0, 1.2, ymax=4.0)
    a.point((XT, 2), color="accent")
    a.point((0, B), label=r"2 - 2\log 2", pos="below right", size="footnotesize")
    a.label((-1.0, 2 * -1.0 + B), "slope 2", pos="right", size="footnotesize", math=False)
    a.caption = r"$f(x) = e^x$: $f^*(2) = 2 \log 2 - 2$"
    b.view(-1.8, 1.9, -0.4, 2.3)
    b.axes(-1.6, 1.6, 0, 2.0, xlabel="x", ylabel="", xticks=[-1, 1], yticks=())
    b.function(g, -1.6, 1.6, ymax=2.0, color="accent", width=0.8)
    b.function(env, -1.6, 1.6, n=321, ymax=2.0, color="ink", width=1.4)
    b.label((0, 1), "g", pos="above right", color="accent")
    b.label((0.5, 0), "g^{**}", pos="above", size="footnotesize")
    b.caption = r"$g(x) = (x^2 - 1)^2$ and $g^{**}$"
