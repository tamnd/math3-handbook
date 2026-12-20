"""C4, Chapter 8, fig:qnwt-model. The quadratic model of f(x) = x - log x at x_0 = 0.5.

Here f'(x) = 1 - 1/x and f''(x) = 1/x^2, so f(0.5) = 0.5 + log 2, f'(0.5) = -1 and f''(0.5) = 4. The model is
m(x) = f(0.5) - (x - 0.5) + 2 (x - 0.5)^2, which has its minimizer at x_1 = 0.5 + 1/4 = 0.75, the Newton step. The
minimizer of f is x* = 1 with f* = 1. The program checks the derivatives by differences, checks that the model
touches f to second order at 0.5, that its minimizer is 0.75 with the value f(0.5) - 1/8, and that
f(0.75) < f(0.5)."""

import math

from mhb.figlib import WIDE, figure

X0 = 0.5


def f(x):
    return x - math.log(x)


F0, D1, D2 = f(X0), 1 - 1 / X0, 1 / X0**2


def m(x):
    return F0 + D1 * (x - X0) + D2 / 2 * (x - X0) ** 2


h = 1e-4
assert D1 == -1 and D2 == 4
assert abs((f(X0 + h) - f(X0 - h)) / (2 * h) - D1) < 1e-7
assert abs((f(X0 + h) - 2 * F0 + f(X0 - h)) / h**2 - D2) < 1e-4
X1 = X0 - D1 / D2
assert X1 == 0.75 and abs(m(X1) - (F0 - 0.125)) < 1e-15
assert all(m(X1) <= m(X1 + d) for d in (-0.1, -0.01, 0.01, 0.1))
assert abs(m(X0 + 0.01) - f(X0 + 0.01)) < 1e-5 and f(X1) < F0 and f(1) == 1

ALT = ("The convex curve y = x - log x for x from 0.2 to 1.7, with its lowest point at (1, 1). A dashed parabola, "
       "the quadratic model, touches the curve at x_0 = 0.5 and bends up faster. The lowest point of the parabola "
       "lies above x_1 = 0.75, between x_0 and the minimizer 1. Dotted vertical lines mark x_0, x_1 and x*.")


@figure("c4-qnwt-model", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def model(c):
    c.view(0.05, 1.85, 0.82, 1.95)
    c.axes(0.1, 1.7, 0.9, 1.8, xlabel="x", ylabel="", origin=(0.1, 0.9), zero="", over=0.08,
           xticks=[0.5, 0.75, 1, 1.5], xticklabels=["0.5", "0.75", "1", "1.5"], yticks=[1, 1.5])
    c.function(f, 0.2, 1.7, color="series1", width=1.1, n=200)
    c.function(m, 0.2, 1.7, color="series2", width=1.0, dash="dashed", n=200, ymax=1.8)
    for x, y in ((X0, F0), (X1, m(X1)), (1.0, 1.0)):
        c.segment((x, 0.9), (x, y), color="muted", width=0.4, dash="dotted")
    c.point((X0, F0), color="ink", r=1.4)
    c.label((X0, F0), "x_0", pos="above right", size="footnotesize", halo=True)
    c.point((X1, m(X1)), color="series2", r=1.4)
    c.label((X1, m(X1)), "x_1", pos="above", size="footnotesize", halo=True)
    c.point((X1, f(X1)), color="series1", r=1.2)
    c.point((1.0, 1.0), color="ink", r=1.4)
    c.label((1.0, 1.0), "x^*", pos="below right", size="footnotesize", halo=True)
    c.label((1.45, f(1.45)), "f", pos="below right", color="series1", size="footnotesize")
    c.label((1.02, m(1.02)), "m_0", pos="left", color="series2", size="footnotesize")
