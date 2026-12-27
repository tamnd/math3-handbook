"""S15, Chapter 12, fig:sys-tangents (03-sys-tangent.md).

The parabola y = x^2 with its tangents y = 2tx - t^2 at t = -1, 0, 1, 2 (slopes -2, 0, 2, 4), in the series colours.
Each tangent meets the y-axis at (0, -t^2), drawn as a hollow point.
"""
from mhb.figlib import WIDE, figure

TS = [(-1, "series1", -2.4, 0.4), (0, "series2", -1.8, 1.8), (1, "series3", -0.4, 2.4), (2, "series4", -0.2, 2.9)]
for t, *_ in TS:
    assert all(x * x - (2 * t * x - t * t) == (x - t) ** 2 for x in range(-4, 5))


@figure("s15-sys-tangents", size=(WIDE, 2.8), aspect="auto", alt="An upward parabola through the origin with four tangent lines. They touch the parabola at (-1, 1), (0, 0), (1, 1) and (2, 4). The tangent at the origin is the x-axis. The other tangents meet the y-axis at two hollow points: the first and the third at height -1, the last at height -4.")
def tangents(c):
    c.axes(-2.6, 3.2, -5, 7, xticks=[-2, -1, 1, 2, 3], yticks=[-4, 2, 4, 6], grid=True)
    c.function(lambda x: x * x, -2.5, 2.6, color="ink")
    for t, col, x0, x1 in TS:
        c.function(lambda x, t=t: 2 * t * x - t * t, x0, x1, color=col, width=1.0)
        c.point((t, t * t), color=col)
        if t != 0:
            c.point((0, -t * t), color=col, hollow=True)
    c.label((2.9, 4 * 2.9 - 4), "t = 2", pos="right", size="footnotesize", color="series4")
    c.label((2.4, 2 * 2.4 - 1), "t = 1", pos="right", size="footnotesize", color="series3")
    c.label((-2.4, -2 * -2.4 - 1), "t = -1", pos="left", size="footnotesize", color="series1")
    c.label((-1.8, 0), "t = 0", pos="above left", size="footnotesize", color="series2")
