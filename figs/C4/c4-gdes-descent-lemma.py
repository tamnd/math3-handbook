"""C4, Chapter 6, fig:gdes-descent-lemma. One step of gradient descent minimizes the quadratic upper bound.

f(x) = log(1 + e^x) + x^2/10 is L-smooth with L = 0.45 (fig:cvxf-strong-smooth of Chapter 2). At x_k = 3 the
descent lemma gives the upper parabola u(x) = f(x_k) + f'(x_k)(x - x_k) + (L/2)(x - x_k)^2. Its minimizer is the
step of gradient descent with t = 1/L, x_{k+1} = x_k - f'(x_k)/L = -0.450, where u has the value
f(x_k) - f'(x_k)^2/(2L) = 1.270. The value f(x_{k+1}) = 0.514 is lower still. The program checks that u lies above f
on a fine grid, and the numbers."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

L, XK = 0.45, 3.0


def f(x):
    return math.log1p(math.exp(x)) + x * x / 10


def df(x):
    return 1 / (1 + math.exp(-x)) + x / 5


FK, GK = f(XK), df(XK)
XN = XK - GK / L
UMIN = FK - GK * GK / (2 * L)


def u(x):
    return FK + GK * (x - XK) + L / 2 * (x - XK) ** 2


GRID = np.linspace(-3, 5, 1601)
assert all(f(x) <= u(x) + 1e-12 for x in GRID)
assert abs(XN + 0.450) < 1e-3 and abs(UMIN - 1.270) < 1e-3 and abs(f(XN) - 0.514) < 1e-3
assert abs(u(XN) - UMIN) < 1e-12
YMAX = 5.0

ALT = ("A convex curve with its lowest point near x = -1.2, and a narrower parabola above it that touches it at the "
       "point x_k = 3 on the right. The lowest point of the parabola lies above the point x_{k+1} = -0.45 of the "
       "axis; the curve at x_{k+1} is lower still. Dashed vertical lines mark x_k and x_{k+1}.")


@figure("c4-gdes-descent-lemma", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def descent_lemma(c):
    c.view(-3.2, 5.3, -0.7, YMAX + 0.4)
    c.axes(-3, 5, 0, YMAX, xlabel="x", ylabel="", xticks=[XN, XK], yticks=[2, 4],
           xticklabels=["x_{k+1}", "x_k"], origin=(0, 0))
    c.function(u, -3, 5, ymax=YMAX, color="ink", width=0.8)
    c.function(f, -3, 5, ymax=YMAX)
    c.segment((XK, 0), (XK, FK), color="muted", width=0.5, dash="dashed")
    c.segment((XN, 0), (XN, UMIN), color="muted", width=0.5, dash="dashed")
    c.segment((XN, UMIN), (XK, UMIN), color="muted", width=0.4, dash="dotted")
    c.point((XK, FK), color="accent")
    c.point((XN, UMIN), color="ink")
    c.point((XN, f(XN)), color="accent")
    c.label((XK + 0.2, UMIN), r"f(x_k) - \tfrac{1}{2L} f'(x_k)^2", pos="right", size="footnotesize")
    c.label((-2.2, u(-2.2)), "u", pos="above right")
    c.label((-2.2, f(-2.2)), "f", pos="below", color="accent")
