"""C4, Chapter 4, fig:ldual-gap. A problem with a positive duality gap.

The problem is: minimize f(x) = (x^2 - 1)^2 - 2x subject to x <= 0, with p* = f(0) = 1. The figure draws the pairs
(u, t) = (x, f(x)). The program checks that f decreases on [-1.6, 0], so p* = 1, that f(x) + 2x = (x^2 - 1)^2 >= 0
with equality at x = -1 and x = 1, so the line t = -2u lies under the curve and touches it twice, and that the
dual function q(lambda) = inf (f(x) + lambda x) is at most 0 on a grid of lambda, with q(2) = 0: d* = 0."""

import numpy as np

from mhb.figlib import WIDE, figure


def f(x):
    return (x * x - 1) ** 2 - 2 * x


X = 1.6
GRID = np.linspace(-3, 3, 60001)
LEFT = [x for x in GRID if -X <= x <= 0]
assert all(f(a) > f(b) for a, b in zip(LEFT, LEFT[1:])) and f(0) == 1
assert all(f(x) + 2 * x >= -1e-12 for x in GRID) and f(1) + 2 == 0 and f(-1) - 2 == 0
for lam in np.linspace(-2, 6, 81):
    assert min(f(x) + lam * x for x in GRID) <= 1e-9
assert abs(min(f(x) + 2 * x for x in GRID)) < 1e-12
FEAS = [(x, f(x)) for x in np.linspace(-X, 0, 161)]
OUT = [(x, f(x)) for x in np.linspace(0, X, 161)]

ALT = ("Axes u and t. A curve comes down from the upper left, at (-1.6, 5.6), through (-1, 2) and (0, 1), to a low "
       "point near (1.1, -2.1), and rises a little to (1.6, -0.8). The part left of the t-axis is in the accent "
       "colour and ends at (0, 1), marked p*. A dashed line through the origin of slope -2 touches the curve at "
       "(-1, 2) and (1, -2), and the origin is marked d*.")


@figure("c4-ldual-gap", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def gap(c):
    c.view(-2.1, 2.2, -3.0, 6.4)
    c.axes(-1.8, 1.8, -2.6, 5.8, xlabel="u", ylabel="t", xticks=[-1, 1], yticks=[-2, 2, 4], zero="")
    c.line((0, 0), (1, -2), color="muted", width=0.7, dash="dashed")
    c.curve(OUT, color="ink", width=0.8)
    c.curve(FEAS)
    c.point((-1, 2), color="ink")
    c.point((1, -2), color="ink")
    c.point((0, 1), label="p^* = 1", pos="above right", color="accent", size="footnotesize")
    c.point((0, 0), label="d^* = 0", pos="below left", size="footnotesize")
