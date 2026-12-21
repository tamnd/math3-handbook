"""C4, Chapter 3, fig:kkt-second-order. The saddle f = y^2 + 2y - x^2 and the constraint y = x^2.

Since f = (y + 1)^2 - x^2 - 1, the level curve f = c is the hyperbola (y + 1)^2 - x^2 = c + 1, with the asymptotes
y + 1 = x and y + 1 = -x through the saddle point (0, -1). The program checks the identity, checks that f = x^2 + x^4
on the parabola, so f > 0 there except at the origin, and checks the eigenvalues -2 and 2 of the Hessian of f and
the eigenvalues 2 and 2 of the Hessian of the Lagrange function with nu = 2."""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def f(x, y):
    return y * y + 2 * y - x * x


for x in np.linspace(-2, 2, 41):
    for y in np.linspace(-3, 2, 41):
        assert abs(f(x, y) - ((y + 1) ** 2 - x * x - 1)) < 1e-12
    assert abs(f(x, x * x) - (x * x + x ** 4)) < 1e-12
    assert f(x, x * x) > 0 or abs(x) < 1e-12
HF = np.array([[-2.0, 0.0], [0.0, 2.0]])
HL = HF + 2 * np.array([[2.0, 0.0], [0.0, 0.0]])
assert np.allclose(np.linalg.eigvalsh(HF), [-2, 2]) and np.allclose(np.linalg.eigvalsh(HL), [2, 2])
X0, X1, Y0, Y1 = -2.2, 2.2, -3.0, 2.4
LEVELS = (-2.0, 0.0, 1.5)                       # the values c of f; (y + 1)^2 - x^2 = c + 1


def branches(cv):
    k = cv + 1
    ts = np.linspace(-2.2, 2.2, 221)
    if k > 0:                                   # upper and lower branches over x
        up = [(t, -1 + math.sqrt(k + t * t)) for t in ts]
        down = [(t, -1 - math.sqrt(k + t * t)) for t in ts]
    else:                                       # left and right branches over y + 1
        up = [(math.sqrt(t * t - k), -1 + t) for t in ts]
        down = [(-math.sqrt(t * t - k), -1 + t) for t in ts]
    keep = lambda pts: [p for p in pts if X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1]
    return keep(up), keep(down)


ALT = ("Hyperbolas around the saddle point (0, -1): the level curves of f, with the two dashed diagonal asymptotes "
       "crossing at the saddle. The level curve f = 0 is drawn darker; its upper branch passes through the origin. "
       "The parabola y = x squared, in the accent colour, touches this branch at the origin and otherwise lies above "
       "it, in the region where f is positive.")


@figure("c4-kkt-second-order", size=(WIDE, 2.9), alt=ALT)
def second_order(c):
    c.view(X0, X1 + 0.6, Y0, Y1)
    c.axes(X0, X1, Y0, Y1 - 0.4, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-1, 1])
    c.segment((-2.0, -3.0), (2.2, 1.2), color="muted", width=0.4, dash="dashed")
    c.segment((2.0, -3.0), (-2.2, 1.2), color="muted", width=0.4, dash="dashed")
    for cv in LEVELS:
        main = cv == 0
        for part in branches(cv):
            c.polyline(part, color="ink" if main else "muted", width=0.8 if main else 0.5)
    c.function(lambda x: x * x, -1.55, 1.55, color="accent")
    c.label((X1, -1 + math.sqrt(1 + X1 * X1)), "f = 0", pos="right", size="footnotesize")
    c.label((X1, -1 + math.sqrt(2.5 + X1 * X1)), "f = 1.5", pos="right", size="footnotesize")
    c.label((math.sqrt(1 + 1.4 ** 2), 0.4), "f = -2", pos="right", size="footnotesize")
    c.label((1.55, 2.4), "y = x^2", pos="left", size="footnotesize", color="accent")
    c.point((0, -1), label="(0, -1)", pos="right", size="footnotesize", gap=6)
    c.point((0, 0), color="accent")
