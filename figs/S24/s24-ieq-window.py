"""S24, Chapter 3, fig:ieq-window (03-ieq-triangle.md).

A window on the graph of y = x^2 near x = 2. Left: the whole graph from 0 to 2.6, with a small box around (2, 4).
Right: the box enlarged. For 1.9 < x < 2.1, the values x^2 lie between 3.61 and 4.41, inside the band from 3.59 to
4.41 that the estimate |x^2 - 4| < 0.41 gives.
"""
from mhb.figlib import WIDE, figure

f = lambda x: x * x
assert abs(f(1.9) - 3.61) < 1e-12 and abs(f(2.1) - 4.41) < 1e-12
assert all(abs(f(2 + t / 1000) - 4) < 0.41 for t in range(-99, 100))

ALT = ("Two panels. Left: the parabola y = x squared for x from 0 to 2.6, with a small shaded box around the point "
       "(2, 4). Right: the box enlarged, with x from 1.85 to 2.15 and y from 3.5 to 4.5. The shaded band from y = 3.59 "
       "to 4.41 spans x from 1.9 to 2.1, and the parabola crosses the band from (1.9, 3.61) to (2.1, 4.41), staying "
       "inside it.")


@figure("s24-ieq-window", size=(WIDE, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def window(a, b):
    a.axes(0, 2.9, 0, 7.2, xticks=[1, 2], yticks=[2, 4, 6])
    a.function(f, 0, 2.6, n=100)
    a.region([(1.9, 3.59), (2.1, 3.59), (2.1, 4.41), (1.9, 4.41)], color="accent", k=0.65, edge="accent")
    a.label((2.6, 6.76), r"y = x^2", pos="right", size="footnotesize")
    a.caption = "The whole graph"
    o = (1.85, 3.5)
    b.axes(1.85, 2.2, 3.5, 4.55, xticks=[1.9, 2, 2.1], yticks=[3.59, 4, 4.41], origin=o, zero="",
           xticklabels=["1.9", "2", "2.1"], yticklabels=["3.59", "4", "4.41"], over=0.02)
    b.region([(1.9, 3.59), (2.1, 3.59), (2.1, 4.41), (1.9, 4.41)], color="accent", k=0.8, edge="accent")
    b.function(f, 1.87, 2.13, n=100)
    b.helper((1.85, 4), (2, 4))
    b.helper((2, 3.5), (2, 4))
    b.point((2, 4), color="accent")
    b.point((1.9, 3.61), color="ink")
    b.point((2.1, 4.41), color="ink")
    b.caption = "The box enlarged"
