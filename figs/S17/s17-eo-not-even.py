"""S17, Chapter 3, fig:eo-not-even (01-eo-even.md).

(a) y = x^2 + 2x with the points (1, 3) and (-1, -1). (b) y = x^2 on [-1, 2] with filled end points.
"""
from mhb.figlib import FULL, figure

f = lambda x: x * x + 2 * x
assert f(1) == 3 and f(-1) == -1


@figure("s17-eo-not-even", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: a parabola with its lowest point at (-1, -1) and the point (1, 3) marked; the two marked points have different heights. Right: a piece of the parabola y = x squared from x = -1 to x = 2, with filled dots at both ends.")
def not_even(a, b):
    a.axes(-3.2, 2, -1.6, 4.5, xticks=[-3, -2, -1, 1], yticks=[-1, 1, 2, 3, 4])
    a.function(f, -3.1, 1.2, color="ink", ymax=4.5)
    a.point((1, 3), "(1, 3)", pos="right", color="accent", size="footnotesize")
    a.point((-1, -1), "(-1, -1)", pos="below left", color="accent", size="footnotesize")
    a.caption = "$y = x^2 + 2x$"
    b.axes(-2.5, 2.5, -0.5, 4.5, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4])
    b.function(lambda x: x * x, -1, 2, color="ink")
    b.point((-1, 1), color="ink")
    b.point((2, 4), color="ink")
    b.segment((-1, 0), (2, 0), color="accent", width=2.2)
    b.caption = "$y = x^2$ on $[-1, 2]$"
