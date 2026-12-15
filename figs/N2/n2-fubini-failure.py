"""N2, Chapter 10, fig:mult-fubini-failure.

The function f(x, y) = (x^2 - y^2)/(x^2 + y^2)^2 on the unit square without the origin. (a) Its level curves f = k
are the lemniscates r^2 = cos(2 theta)/k, for k = +-1, +-2, +-4, +-8; f > 0 below the diagonal and f < 0 above it,
and |f| is unbounded near the origin. (b) The inner integrals: the integral of f(x, y) over y in [0, 1] is
F(x) = 1/(1 + x^2), and the integral over x in [0, 1] is G(y) = -1/(1 + y^2). So the two iterated integrals are
pi/4 and -pi/4.

The method: the program checks F and G with Simpson's rule at several points, and checks that the lemniscates are
level curves of f.
"""

import math

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return (x * x - y * y) / (x * x + y * y) ** 2


def simpson(g, a, b, n=4000):
    t = np.linspace(a, b, n + 1)
    w = np.ones(n + 1)
    w[1:-1:2], w[2:-1:2] = 4, 2
    return (b - a) / n / 3 * (w * g(t)).sum()


for x in (0.3, 0.5, 1.0):
    assert abs(simpson(lambda y: f(x, y), 0, 1) - 1 / (1 + x * x)) < 1e-6
    assert abs(simpson(lambda s: f(s, x), 0, 1) + 1 / (1 + x * x)) < 1e-6


def lemniscate(k):
    th = np.linspace(-math.pi / 4, math.pi / 4, 201) if k > 0 else np.linspace(math.pi / 4, 3 * math.pi / 4, 201)
    r = np.sqrt(np.maximum(np.cos(2 * th) / k, 0))
    pts = [(rr * math.cos(t), rr * math.sin(t)) for rr, t in zip(r, th)]
    for x, y in pts[20:-20:20]:
        assert abs(f(x, y) - k) < 1e-6 * abs(k)
    return [(x, y) for x, y in pts if 0 <= x <= 1 and 0 <= y <= 1]


ALT = ("Left: the unit square with its diagonal. Below the diagonal, nested curved loops through the origin are the "
       "level curves f = 1, 2, 4, 8, and above it the mirror loops are f = -1, -2, -4, -8; f is positive below the "
       "diagonal and negative above. Right: the graph of 1/(1 + x^2) above the axis and of -1/(1 + y^2) below it, "
       "for values from 0 to 1.")


@figure("n2-fubini-failure", size=(4.8, 2.2), panels=2, share=False, alt=ALT)
def failure(a, b):
    a.view(-0.15, 1.2, -0.15, 1.2)
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.6)
    a.segment((0, 0), (1, 1), color="muted", dash="dashed", width=0.5)
    for k in (1, 2, 4, 8):
        a.path(lemniscate(k), color="accent", width=0.7)
        a.path(lemniscate(-k), color="ink", width=0.7)
    a.label((0.85, 0.6), "f > 0", pos="center", size="small", color="accent")
    a.label((0.6, 0.88), "f < 0", pos="center", size="small")
    a.caption = "level curves of $f$"
    b.axes(0, 1.1, -1.1, 1.1, xlabel="t", ylabel="", xticks=[1], yticks=[-1, -0.5, 0.5, 1])
    b.function(lambda t: 1 / (1 + t * t), 0, 1, color="accent", width=1.0)
    b.function(lambda t: -1 / (1 + t * t), 0, 1, color="ink", width=1.0)
    b.label((0.6, 1 / 1.36), r"F(t) = \tfrac{1}{1 + t^2}", pos="above right", size="small", color="accent")
    b.label((0.6, -1 / 1.36), r"G(t) = -\tfrac{1}{1 + t^2}", pos="below right", size="small")
    b.caption = "the inner integrals"
