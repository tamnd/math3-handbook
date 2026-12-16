"""S24, Chapter 12, fig:rfc-opening (index.md).

The three tasks of the milestone of the book. (a) The graph of y = x^2 e^(-x) for x from -0.9 to 7: it touches the
x-axis at 0, has its highest point for x >= 0 at (2, 4/e^2) = (2, 0.541), and falls towards 0 on the right.
(b) The ellipse x^2/9 + y^2/4 = 1 with its vertices (+-3, 0) and (0, +-2). (c) The graph of y = 2^x near (0, 1), with
the secant line to (1, 2) of slope 1 and the dashed line through (0, 1) of slope ln 2 = 0.693.
"""
import math

from mhb.figlib import FULL, figure

f = lambda x: x * x * math.exp(-x)
PEAK = 4 * math.exp(-2)
assert abs(PEAK - 0.5413) < 1e-4 and f(1.9) < PEAK and f(2.1) < PEAK
assert abs((2 ** 1 - 1) / 1 - 1) < 1e-12 and abs(math.log(2) - 0.6931) < 1e-4

ALT = ("Three panels. Panel a: the graph of y = x squared times e to the minus x, coming down steeply from the upper "
       "left, touching the x-axis at the origin, rising to a low hump of height about 0.54 at x = 2, and then falling "
       "slowly towards the x-axis. Panel b: an ellipse centred at the origin, 6 wide and 4 high, with its four "
       "vertices marked. Panel c: the rising graph of y = 2 to the x through (0, 1), a secant line from (0, 1) to "
       "(1, 2), and a dashed line through (0, 1) that is less steep and touches the curve there.")


@figure("s24-rfc-opening", size=(FULL, 1.9), panels=3, aspect="auto", share=False, ratios=(1.15, 1.6, 0.9), alt=ALT)
def opening(a, b, c):
    a.axes(-1, 7, 0, 2.0, xticks=[0, 2, 4, 6], yticks=[0.5, 1, 1.5, 2], over=0.3, origin=(-1, 0), zero="")
    a.function(f, -0.92, 7, ymax=2.05)
    a.point((2, PEAK), color="accent", r=1.6)
    a.caption = r"$y = x^2 e^{-x}$"
    t = [2 * math.pi * k / 200 for k in range(201)]
    b.axes(-3.6, 3.6, -2.6, 2.6, xticks=(), yticks=(), over=0.3, zero="")
    b.curve([(3 * math.cos(s), 2 * math.sin(s)) for s in t])
    for p, t2, pos in (((3, 0), "3", "below right"), ((-3, 0), "-3", "below left"), ((0, 2), "2", "above right"),
                       ((0, -2), "-2", "below right")):
        b.point(p, t2, pos=pos, color="accent", r=1.5, lcolor="ink", size="footnotesize")
    b.caption = r"$\frac{x^2}{9} + \frac{y^2}{4} = 1$"
    c.axes(-1.2, 1.3, 0, 2.6, xticks=[-1, 1], yticks=[2], over=0.2)
    c.function(lambda x: 2 ** x, -1.2, 1.3)
    c.segment((-0.6, 0.4), (1.3, 2.3), color="ink", width=0.7)
    m = math.log(2)
    c.segment((-1.2, 1 - 1.2 * m), (1.3, 1 + 1.3 * m), color="muted", dash="dashed")
    c.point((0, 1), "1", pos="above left", color="ink", r=1.5, size="footnotesize")
    c.point((1, 2), color="ink", r=1.5)
    c.caption = r"$y = 2^x$ near $x = 0$"
