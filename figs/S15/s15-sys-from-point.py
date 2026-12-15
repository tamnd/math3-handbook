"""S15, Chapter 12, fig:sys-from-point (03-sys-tangent.md).

From the point (0, -1), the two tangents y = 2x - 1 and y = -2x - 1 of y = x^2, with the points of contact (1, 1) and
(-1, 1).
"""
from mhb.figlib import WIDE, figure

for k in (2, -2):
    assert k * k - 4 == 0


@figure("s15-sys-from-point", size=(WIDE, 2.4), aspect="auto", alt="An upward parabola through the origin and a point at (0, -1) below it. Two lines go up from this point, one to the right and one to the left. They touch the parabola at (1, 1) and (-1, 1).")
def from_point(c):
    c.axes(-3, 3, -2, 5, xticks=[-2, -1, 1, 2], yticks=[2, 4], grid=True)
    c.function(lambda x: x * x, -2.2, 2.2, color="ink")
    c.function(lambda x: 2 * x - 1, -0.4, 2.8, color="accent")
    c.function(lambda x: -2 * x - 1, -2.8, 0.4, color="accent")
    c.point((0, -1), "(0, -1)", pos="right", color="ink")
    c.point((1, 1), "(1, 1)", pos="right", color="accent")
    c.point((-1, 1), "(-1, 1)", pos="left", color="accent")
    c.label((2.8, 4.6), "y = 2x - 1", pos="right", size="footnotesize", color="accent")
    c.label((-2.8, 4.6), "y = -2x - 1", pos="left", size="footnotesize", color="accent")
