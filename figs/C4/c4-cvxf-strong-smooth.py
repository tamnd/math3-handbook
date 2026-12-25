"""C4, Chapter 2, fig:cvxf-strong-smooth. A function between its two quadratic bounds.

f(x) = log(1 + e^x) + x^2/10 has f''(x) = s(x)(1 - s(x)) + 1/5 with the logistic s(x) = 1/(1 + e^-x). The first term
lies in (0, 1/4], so f is strongly convex with mu = 0.2 and L-smooth with L = 0.45. At x0 = 1 the lower parabola
f(x0) + f'(x0)(x - x0) + (mu/2)(x - x0)^2 and the upper parabola with L in place of mu touch the graph, and the graph
lies between them; the dashed line is the tangent. The program checks the bounds on f'' and the two inequalities on
a fine grid."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

MU, L, X0 = 0.2, 0.45, 1.0


def s(x):
    return 1 / (1 + math.exp(-x))


def f(x):
    return math.log1p(math.exp(x)) + x * x / 10


def d2(x):
    return s(x) * (1 - s(x)) + 0.2


F0, G0 = f(X0), s(X0) + 0.2
GRID = np.linspace(-4, 5, 1801)
assert all(MU < d2(x) <= L + 1e-15 for x in GRID) and abs(d2(0) - L) < 1e-15


def tang(x):
    return F0 + G0 * (x - X0)


def low(x):
    return tang(x) + MU / 2 * (x - X0) ** 2


def up(x):
    return tang(x) + L / 2 * (x - X0) ** 2


assert all(low(x) - 1e-12 <= f(x) <= up(x) + 1e-12 for x in GRID)
YMAX = 6.0

ALT = ("A convex curve with its lowest point near x = -1, and two parabolas that touch it at x = 1. The wider "
       "parabola lies below the curve and the narrower one above it. A dashed straight line, the tangent at x = 1, "
       "lies below all three.")


@figure("c4-cvxf-strong-smooth", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def strong_smooth(c):
    c.view(-4.3, 5.4, -1.2, YMAX + 0.4)
    c.axes(-4, 5, -1, YMAX, xlabel="x", ylabel="", xticks=[-2, 1, 2, 4], yticks=[2, 4],
           halo=("x-2",))
    c.function(tang, -4, 5, n=2, ymax=YMAX, color="muted", width=0.5, dash="dashed")
    c.function(up, -4, 5, ymax=YMAX, color="ink", width=0.8)
    c.function(low, -4, 5, ymax=YMAX, color="ink", width=0.8, dash="dashed")
    c.function(f, -4, 5, ymax=YMAX)
    c.point((X0, F0), color="accent")
    c.label((-3.7, up(-3.7)), r"L", pos="above", size="footnotesize")
    c.label((-3.0, low(-3.0)), r"\mu", pos="below left", size="footnotesize")
    c.label((-3.0, f(-3.0)), "f", pos="below", color="accent")
