"""S24, Chapter 10, fig:are-opening (index.md).

The unit square and the parabola y = x^2. The region under the parabola is shaded; the dashed diagonal y = x cuts the
square in half. The chapter shows that the shaded area is 1/3.
"""
from mhb.figlib import figure

PTS = [(i / 100, (i / 100) ** 2) for i in range(101)]
# The shaded region lies under the diagonal, so its area is less than 1/2.
assert all(y <= x for x, y in PTS)

ALT = ("Axes with x and y from 0 to 1. The unit square is outlined. The parabola y = x squared rises from the origin "
       "to the corner (1, 1), and the region under it, between the parabola and the x-axis, is shaded. A dashed "
       "diagonal from the origin to (1, 1) lies above the parabola.")


@figure("s24-are-opening", size=(2.4, 2.3), alt=ALT)
def opening(c):
    c.axes(0, 1.1, 0, 1.1, xticks=[1], yticks=[1], over=0.12)
    c.region(PTS + [(1, 0)])
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.6)
    c.segment((0, 0), (1, 1), color="muted", dash="dashed")
    c.function(lambda x: x * x, 0, 1)
    c.label((0.78, 0.14), "?", size="large", math=False)
    c.label((0.66, 0.36), "y = x^2", pos="right", size="footnotesize")
