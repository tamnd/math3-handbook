"""S24, Chapter 2, fig:nfo-damped (01-nfo-sums-products.md).

The damped wave y = e^(-x/4) sin x on [0, 4 pi] inside its envelope y = e^(-x/4) and y = -e^(-x/4) (dashed). It touches
the upper envelope at pi/2 and 5 pi/2, where sin x = 1, and the lower one at 3 pi/2 and 7 pi/2.
"""
import math

from mhb.figlib import WIDE, figure

h = lambda x: math.exp(-x / 4)
y = lambda x: h(x) * math.sin(x)
assert all(abs(y(k * 0.05)) <= h(k * 0.05) + 1e-12 for k in range(252))
assert abs(y(math.pi / 2) - h(math.pi / 2)) < 1e-12 and abs(y(5 * math.pi / 2) - h(5 * math.pi / 2)) < 1e-12
assert abs(h(2 * math.pi) / h(0) - math.exp(-math.pi / 2)) < 1e-12

ALT = ("A wave for x from 0 to 4 pi that starts at the origin and swings up and down with shrinking height. Two "
       "dashed curves, y = e to the minus x over 4 and its mirror image below the axis, close in on the axis from "
       "heights 1 and minus 1. The wave touches the upper dashed curve at pi over 2 and 5 pi over 2 and the lower "
       "one at 3 pi over 2 and 7 pi over 2, and crosses the axis at the multiples of pi.")


@figure("s24-nfo-damped", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def damped(c):
    X = 4 * math.pi
    c.axes(0, X + 0.5, -1.1, 1.1, xticks=[k * math.pi for k in range(1, 5)],
           xticklabels=["", r"2\pi", "", ""], yticks=[-1, -0.5, 0.5, 1])
    # The curve leaves the axis down to the right of pi, and the lower envelope runs just under the axis at
    # 3 pi and 4 pi: set pi to the left and the other two under the envelope.
    c.label((math.pi, 0), r"\pi", pos="below left", size="footnotesize", gap=2.6)
    for k in (3, 4):
        c.label((k * math.pi, 0), rf"{k}\pi", pos="below", size="footnotesize", gap=9)
    c.function(h, 0, X, color="ink", dash="dashed")
    c.function(lambda x: -h(x), 0, X, color="ink", dash="dashed")
    c.function(y, 0, X, n=400)
    for x in (math.pi / 2, 5 * math.pi / 2):
        c.point((x, h(x)), color="accent")
    for x in (3 * math.pi / 2, 7 * math.pi / 2):
        c.point((x, -h(x)), color="accent")
    c.label((2.6, h(2.6)), r"y = e^{-x/4}", pos="above right", size="footnotesize")
    c.label((1.4, -h(1.4)), r"y = -e^{-x/4}", pos="below right", size="footnotesize")
