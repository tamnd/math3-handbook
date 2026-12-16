"""S24, Chapter 4, fig:con-parabolas-similar (04-con-parabola.md).

All parabolas have the same shape. The map (x, y) -> (2x, 2y) takes y = x^2 onto y = x^2/2: the point (t, t^2) goes to
(2t, 2t^2), and 2t^2 = (2t)^2/2. The figure shows both curves and three rays from the vertex, each taking a point of
the first curve to the point of the second at twice the distance.
"""
from mhb.figlib import WIDE, figure

for t in (0.5, 1.0, 1.5):
    X, Y = 2 * t, 2 * t * t
    assert abs(Y - X * X / 2) < 1e-12

ALT = ("Axes with x from -4 to 4 and y from 0 to 5. The narrow parabola y = x squared and the wider parabola y = x "
       "squared over 2, both with the vertex at the origin. Three dashed rays from the origin pass through a point on "
       "the narrow parabola, at x = 0.5, 1 and 1.5, and on to the point at twice the distance on the wide one.")


@figure("s24-con-parabolas-similar", size=(WIDE, 2.4), aspect="equal", alt=ALT)
def similar(cv):
    cv.axes(-3.6, 3.6, 0, 5, xticks=[-2, -1, 1, 2, 3], yticks=[1, 2, 3, 4])
    cv.function(lambda x: x * x, -2.2, 2.2, ymax=5)
    cv.function(lambda x: x * x / 2, -3.2, 3.2, ymax=5, color="ink")
    for t in (0.5, 1.0, 1.5):
        cv.segment((0, 0), (2 * t, 2 * t * t), color="muted", dash="dashed")
        cv.point((t, t * t), color="accent")
        cv.point((2 * t, 2 * t * t), color="ink")
    cv.label((-2.2, 4.84), "y = x^2", pos="right", size="footnotesize")
    cv.label((-3.16, 5.0), "y = x^2/2", pos="left", size="footnotesize")
