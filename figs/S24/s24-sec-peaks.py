"""S24, Chapter 9, fig:sec-peaks (05-sec-slope-function.md).

(a) A peak at (-1, 2) and a valley at (1, -2) of y = x^3 - 3x, with level tangents. (b) A flat point of y = x^3 at
the origin: the tangent is the x-axis, but the graph rises on both sides of it.
"""
from mhb.figlib import WIDE, figure


def f(x):
    return x ** 3 - 3 * x


assert all(f(x) <= 2 for x in (-1.5, -1.2, -0.8, -0.5)) and all(f(x) >= -2 for x in (0.5, 0.8, 1.2, 1.5))
assert all((x ** 3 < 0) == (x < 0) for x in (-0.5, -0.1, 0.1, 0.5))

ALT = ("Two panels. Panel a: the cubic x cubed minus 3x with a level dashed tangent on top of its peak at (-1, 2) and "
       "another below its valley at (1, -2). Panel b: the cubic x cubed through the origin, where its tangent is the "
       "x-axis; the curve is below the axis on the left and above it on the right, a flat point.")


@figure("s24-sec-peaks", size=(WIDE, 1.9), panels=2, aspect="auto", alt=ALT)
def peaks(a, b):
    a.axes(-2.2, 2.2, -2.8, 2.8, xticks=[-1, 1], yticks=[])
    a.function(f, -2.05, 2.05)
    a.segment((-1.6, 2), (-0.4, 2), color="ink", dash="dashed", width=0.9)
    a.segment((0.4, -2), (1.6, -2), color="ink", dash="dashed", width=0.9)
    a.point((-1, 2), color="ink", r=1.5)
    a.point((1, -2), color="ink", r=1.5)
    a.text((-1, 2), "peak", pos="above", size="footnotesize")
    a.text((1, -2), "valley", pos="below", size="footnotesize")
    a.caption = "a peak and a valley"
    b.axes(-1.6, 1.6, -2.8, 2.8, xticks=[-1, 1], yticks=[])
    b.function(lambda x: x ** 3, -1.4, 1.4)
    b.point((0, 0), color="ink", r=1.5)
    b.text((0, 0), "flat point", pos="above left", size="footnotesize", gap=6)
    b.caption = "a flat point"
