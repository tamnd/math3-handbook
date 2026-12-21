"""C4, Chapter 4, fig:ldual-fenchel. Fenchel duality in one variable.

The functions are f(x) = x^2 and g(x) = (x - 3)^2 / 2, and the primal value is the least vertical distance
inf (f(x) + g(x)) between the graphs of f and -g. The dual picks parallel lines of slope y, one under f and one over
-g, and maximizes their distance -f*(y) - g*(-y) = -3y^2/4 + 3y. The program checks that the primal minimum is 3 at
x = 1, the dual maximum is 3 at y = 2, and that the lines t = 2x - 1 and t = 2x - 4 separate the graphs."""

import numpy as np

from mhb.figlib import WIDE, figure


def f(x):
    return x * x


def mg(x):
    return -0.5 * (x - 3) ** 2


X = np.linspace(-6, 10, 160001)
assert abs(min(f(X) - mg(X)) - 3) < 1e-9 and abs(X[np.argmin(f(X) - mg(X))] - 1) < 1e-4
Y = np.linspace(-4, 8, 120001)
assert abs(max(-0.75 * Y * Y + 3 * Y) - 3) < 1e-9 and abs(Y[np.argmax(-0.75 * Y * Y + 3 * Y)] - 2) < 1e-4
for y in (-1.0, 0.5, 2.0, 3.5):        # the conjugates f*(y) = y^2/4 and g*(z) = z^2/2 + 3z, by a grid
    assert abs(max(y * X - f(X)) - y * y / 4) < 1e-6
    assert abs(max(-y * X - 0.5 * (X - 3) ** 2) - (y * y / 2 - 3 * y)) < 1e-6
assert all(f(X) >= 2 * X - 1 - 1e-12) and all(mg(X) <= 2 * X - 4 + 1e-12)
X0, X1, T = -1.4, 3.8, 6.0

ALT = ("Axes x and t. An upward parabola f through the origin, and below it a downward parabola -g with its top at "
       "(3, 0). Two parallel dashed lines of slope 2 touch them at x = 1: the upper one touches f at (1, 1) and the "
       "lower one touches -g at (1, -2). A vertical segment of length 3 joins the two points of contact.")


@figure("c4-ldual-fenchel", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def fenchel(c):
    c.view(X0 - 0.3, X1 + 0.7, -T - 0.4, T + 0.6)
    c.axes(X0, X1, -T, T, xlabel="x", ylabel="t", xticks=[1, 3], yticks=[-4, -2, 2, 4], halo=("x1",))
    c.function(lambda x: 2 * x - 1, X0, X1, n=2, ymax=T, color="muted", width=0.7, dash="dashed")
    c.function(lambda x: 2 * x - 4, X0, X1, n=2, ymax=T, color="muted", width=0.7, dash="dashed")
    c.function(f, X0, X1, ymax=T)
    c.function(mg, X0, X1, ymax=T, color="ink", width=1.0)
    c.segment((1, 1), (1, -2), color="accent", width=0.8)
    c.point((1, 1), color="accent")
    c.point((1, -2), color="ink")
    c.label((1, -1.2), "3", pos="left", size="footnotesize", color="accent")
    c.label((2.1, f(2.1)), "f", pos="left", color="accent")
    c.label((2.0, mg(2.0)), "-g", pos="below right")
