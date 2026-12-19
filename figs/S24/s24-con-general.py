"""S24, Chapter 4, fig:con-general (05-con-general.md).

The two worked equations of the last section after completing the squares. (a) 4x^2 + 9y^2 - 16x + 18y - 11 = 0 is
(x - 2)^2/9 + (y + 1)^2/4 = 1, an ellipse with the centre (2, -1). (b) x^2 - 4y^2 - 2x - 8y - 7 = 0 is
(x - 1)^2/4 - (y + 1)^2 = 1, a hyperbola with the centre (1, -1) and the asymptotes y + 1 = +-(x - 1)/2.
"""
import math

from mhb.figlib import WIDE, figure


def e1(x, y):
    return 4 * x * x + 9 * y * y - 16 * x + 18 * y - 11


def h1(x, y):
    return x * x - 4 * y * y - 2 * x - 8 * y - 7


for t in (0.3, 1.1, 2.0):
    assert abs(e1(2 + 3 * math.cos(t), -1 + 2 * math.sin(t))) < 1e-9
    assert abs(h1(1 + 2 * math.cosh(t), -1 + math.sinh(t))) < 1e-9

ALT = ("Two panels. Panel a: an ellipse centred at (2, -1), reaching from x = -1 to x = 5 and from y = -3 to y = 1, "
       "with its centre marked. Panel b: a hyperbola centred at (1, -1) with branches opening left and right from the "
       "vertices (-1, -1) and (3, -1), and dashed asymptotes of slope one half and minus one half through the centre.")


@figure("s24-con-general", size=(WIDE, 2.4), panels=2, ratios=(1, 1.4), aspect="equal", alt=ALT)
def general(a, b):
    a.axes(-2, 6, -4, 2, xticks=[], yticks=[])
    a.curve([(2 + 3 * math.cos(t / 60 * math.pi), -1 + 2 * math.sin(t / 60 * math.pi)) for t in range(121)])
    a.point((2, -1), "(2, -1)", pos="below", color="ink")
    a.caption = "an ellipse"
    b.axes(-5, 7, -4, 2, xticks=[], yticks=[], zero="")
    b.label((0, 0), "0", pos="above left", size="footnotesize", gap=2.6)   # off the asymptote under the origin
    for s in (1, -1):
        b.segment((-5, -1 - s * 3), (7, -1 + s * 3), color="muted", dash="dashed")
    ts = [-1.25 + 2.5 * i / 100 for i in range(101)]
    for s in (1, -1):
        b.curve([(1 + s * 2 * math.cosh(t), -1 + math.sinh(t)) for t in ts])
    b.point((1, -1), color="ink")
    b.label((1, -1), "(1, -1)", pos=-78, gap=13)   # down in the gap between the asymptotes
    b.point((-1, -1), color="ink")
    b.point((3, -1), color="ink")
    b.caption = "a hyperbola"
