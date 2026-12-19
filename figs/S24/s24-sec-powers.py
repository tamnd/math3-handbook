"""S24, Chapter 9, fig:sec-powers (03-sec-powers.md).

(a) y = x^2, x^3 and x^4 pass through (1, 1), where their tangents (dashed) have the slopes 2, 3 and 4 = n * 1^(n-1).
(b) y = sqrt(x) and y = 1/x pass through (1, 1) too, with tangents of slopes 1/2 and -1.
"""
import math

from mhb.figlib import WIDE, figure


def secant(f, a, h):
    return (f(a + h) - f(a)) / h


for n in (2, 3, 4):
    assert abs(secant(lambda x: x ** n, 1, 1e-7) - n) < 1e-5
assert abs(secant(math.sqrt, 1, 1e-7) - 0.5) < 1e-6 and abs(secant(lambda x: 1 / x, 1, 1e-7) + 1) < 1e-6

ALT = ("Two panels. Panel a: the curves x squared, x cubed and x to the fourth for x from 0 to about 1.3, all through "
       "(1, 1), with short dashed tangents there of slopes 2, 3 and 4. Panel b: the curves square root of x and 1 over "
       "x for x from 0.3 to 2.5, crossing at (1, 1), with dashed tangents of slopes one half and -1.")


@figure("s24-sec-powers", size=(WIDE * 1.15, 2.3), panels=2, aspect="auto", alt=ALT)
def powers(a, b):
    a.axes(0, 1.45, 0, 2.3, xticks=[0.5, 1], yticks=[1, 2])
    for n, top, where in ((2, 1.45, "right"), (3, 1.3, "above right"), (4, 1.2, "left")):
        a.function(lambda x, n=n: x ** n, 0, top)
        a.segment((1 - 0.3, 1 - 0.3 * n), (1 + 0.28, 1 + 0.28 * n), color="ink", dash="dashed", width=0.7)
        a.label((top, top ** n), f"x^{n}", pos=where, color="accent", size="footnotesize")
    a.point((1, 1), color="ink")
    a.caption = "slopes 2, 3 and 4"
    b.axes(0, 2.6, 0, 2.3, xticks=[1, 2], yticks=[1, 2])
    b.function(math.sqrt, 0.0, 2.5)
    b.function(lambda x: 1 / x, 0.45, 2.5)
    b.segment((0.2, 1 - 0.4), (2.4, 1 + 0.7), color="ink", dash="dashed", width=0.7)
    b.segment((0.2, 1.8), (1.9, 0.1), color="ink", dash="dashed", width=0.7)
    b.label((2.5, math.sqrt(2.5)), "\\sqrt{x}", pos="below left", color="accent", size="footnotesize",
            gap=5)   # under the tangent
    b.label((2.5, 0.4), "\\frac{1}{x}", pos="above", color="accent", size="footnotesize")
    b.point((1, 1), color="ink")
    b.caption = "slopes $\\frac12$ and $-1$"
