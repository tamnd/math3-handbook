"""N9, Chapter 2, fig:pfo-steepening. Five profiles of u_t + u u_x = 0 with g(x) = 1/(1 + x^2) up to T = 1.5396.

The profile at the time t is the curve (xi + t g(xi), g(xi)). The program checks that x increases with xi at each of the
five times, that the least slope at t < T is -1/(T - t), and that dx/dxi = 0 at xi = 1/sqrt 3 for t = T.
"""

import math

from mhb.figlib import FULL, figure

T = 8 / (3 * math.sqrt(3))
assert abs(T - 1.5396) < 1e-4
TIMES = [0, 0.4, 0.8, 1.2, T]


def g(x):
    return 1 / (1 + x * x)


def dg(x):
    return -2 * x * g(x) ** 2


XI = [-3 + 0.01 * i for i in range(801)]
for t in TIMES:
    xs = [s + t * g(s) for s in XI]
    assert all(q > p for p, q in zip(xs, xs[1:]))
    if t < T:
        assert abs(min(dg(s) / (1 + t * dg(s)) for s in XI) + 1 / (T - t)) < 1e-3
assert abs(1 + T * dg(1 / math.sqrt(3))) < 1e-12

ALT = ("Five bell-shaped curves of height 1 over the x axis, for the times 0, 0.4, 0.8, 1.2 and T. The peaks move to "
       "the right, from 0 to 1.54. The right sides become steeper, and the last curve has a vertical tangent at the "
       "marked point (sqrt 3, 3/4).")


@figure("n9-pfo-steepening", size=(FULL * 0.9, 2.1), aspect="auto", alt=ALT)
def steepening(c):
    c.axes(-3, 4.6, 0, 1.25, xlabel="x", ylabel="u", xticks=[-2, 2, 4], yticks=[], over=0.25)
    for t, col in zip(TIMES, ("series1", "series2", "series3", "series4", "series5")):
        pts = [(s + t * g(s), g(s)) for s in XI]
        c.curve([p for p in pts if p[0] <= 4.4], color=col, width=1.4 if t == T else 0.9)
        name = "T" if t == T else f"{t:g}"
        c.label((t, 1), name, pos="above right" if t == 0 else "above", size="scriptsize", color=col, gap=3)
    c.point((math.sqrt(3), 0.75), color="ink", r=1.8)
