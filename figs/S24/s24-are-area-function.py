"""S24, Chapter 10, fig:are-area-function (05-are-area-function.md).

Panel a: the region under f(t) = t^2 from 0 to x, whose area is A(x) = x^3/3. Panel b: the graph of A, with its
tangent at x = 1. The tangent has slope 1 = f(1): the slope of the area function is the height of f.
"""
from mhb.figlib import WIDE, figure

A = lambda x: x ** 3 / 3
h = 1e-6
assert abs((A(1 + h) - A(1 - h)) / (2 * h) - 1) < 1e-6 and abs(A(1.5) - 1.125) < 1e-12

ALT = ("Two panels. Left panel: the parabola y = t squared for t from 0 to 1.6, with the region under it from 0 to "
       "x = 1.3 shaded and marked A(x). Right panel: the graph of A(x) = x cubed over 3 for x from 0 to 1.6, rising "
       "slowly and then faster, with the tangent line at the point (1, 1/3); the tangent has slope 1.")


@figure("s24-are-area-function", size=(WIDE, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def area_function(a, b):
    X = 1.3
    pts = [(X * i / 60, (X * i / 60) ** 2) for i in range(61)]
    a.region(pts + [(X, 0)])
    a.axes(0, 1.7, 0, 2.6, xlabel="t", ylabel="", xticks=[1], yticks=[1, 2], over=0.12)
    a.function(lambda t: t * t, 0, 1.6)
    a.segment((X, 0), (X, X * X), width=0.6)
    a.label((X, 0), "x", pos="below")
    a.label((0.95, 0.3), "A(x)", size="footnotesize")
    a.label((1.6, 2.56), "f(t) = t^2", pos="left", size="footnotesize")
    a.caption = "the area $A(x)$ under $f$"
    b.axes(0, 1.7, 0, 1.45, xticks=[1], yticks=[1], over=0.08)
    b.function(A, 0, 1.6)
    b.segment((0.5, A(1) - 0.5), (1.6, A(1) + 0.6), color="muted", dash="dashed")
    b.point((1, A(1)), "(1, \\tfrac13)", pos="right", size="footnotesize")
    b.label((1.6, A(1.6)), "y = A(x)", pos="left", size="footnotesize")
    b.caption = "the graph of $A$, with slope $f(1) = 1$ at $x = 1$"
