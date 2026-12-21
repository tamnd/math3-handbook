"""C4, Chapter 9, fig:ipm-barrier. The barrier phi(x) = -log x - log(1 - x) of the interval [0, 1] and the barrier
problems t x + phi(x) of min x on [0, 1] for t = 1, 4 and 16.

Setting the derivative t - 1/x + 1/(1 - x) to 0 gives t x^2 - (t + 2) x + 1 = 0, so the central path is
x*(t) = (t + 2 - sqrt(t^2 + 4))/(2t): x*(1) = (3 - sqrt 5)/2 = 0.382, x*(4) = 0.191 and x*(16) = 0.0586, which move to
the solution 0 (TestBarrierInterval). The minimizer of phi is the analytic centre 1/2 with phi(1/2) = 2 log 2. The
program checks the roots and that the derivative changes sign there."""

import math

from mhb.figlib import WIDE, figure

TS = (1, 4, 16)


def xstar(t):
    return (t + 2 - math.sqrt(t * t + 4)) / (2 * t)


def g(t, x):
    return t * x - math.log(x) - math.log(1 - x)


assert abs(xstar(1) - (3 - math.sqrt(5)) / 2) < 1e-15 and abs(xstar(1) - 0.382) < 1e-3
assert abs(xstar(4) - 0.191) < 1e-3 and abs(xstar(16) - 0.0586) < 1e-4
for t in TS:
    x = xstar(t)
    assert abs(t * x * x - (t + 2) * x + 1) < 1e-14
    d = lambda u: t - 1 / u + 1 / (1 - u)                      # noqa: E731
    assert d(x - 1e-6) < 0 < d(x + 1e-6)
YMAX = 8.0
PIECES = ((1e-4, 0.02), (0.02, 0.98), (0.98, 1 - 1e-4))

ALT = ("A plot over the interval from 0 to 1. A grey U-shaped curve, the barrier -log x - log(1 - x), has its "
       "minimum 2 log 2 at x = 1/2 and goes to infinity at both ends. Three coloured curves, for t = 1, 4 and 16, add "
       "the line t x to it; each has its minimum marked by a dot, at 0.38, 0.19 and 0.059, so the minimizers move "
       "to the left end 0 as t grows.")


@figure("c4-ipm-barrier", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def barrier(c):
    c.view(-0.08, 1.1, -0.9, YMAX + 0.8)
    c.axes(0, 1, 0, YMAX, xlabel="x", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[2, 4, 6, 8], over=0.05)
    c.segment((1, 0), (1, YMAX), color="light", width=0.4)
    for a, b in PIECES:
        c.function(lambda x: g(0, x), a, b, n=200, ymax=YMAX, color="muted", width=0.8)
    for t, col in zip(TS, ("series1", "series2", "series3")):
        for a, b in PIECES:
            c.function(lambda x, t=t: g(t, x), a, b, n=200, ymax=YMAX, color=col, width=0.9)
        c.point((xstar(t), g(t, xstar(t))), color=col, r=1.6)
        c.segment((xstar(t), 0), (xstar(t), g(t, xstar(t))), color=col, width=0.4, dash="dotted")
    c.label((0.5, 2 * math.log(2)), r"\varphi", pos="below", color="muted", size="footnotesize")
    c.label((0.62, g(1, 0.62)), "t = 1", pos="above left", color="series1", size="footnotesize")
    c.label((0.55, g(4, 0.55)), "t = 4", pos="below right", color="series2", size="footnotesize")
    c.label((0.4, g(16, 0.4)), "t = 16", pos="right", color="series3", size="footnotesize")
