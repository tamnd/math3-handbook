"""S17, Chapter 12, fig:sgn-sqrt (04-sgn-abs-roots.md).

y = sqrt(x + 2) and y = x: sqrt(x + 2) > x exactly on [-2, 2). Squaring at once gives only (-1, 2): the part
[-2, -1] is lost.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

s = lambda x: sqrt(x + 2)
assert s(2) == 2 and s(-2) == 0 and s(-1) == 1
assert all(s(x) > x for x in (-2, -1.5, -1, 0, 1.9)) and s(3) < 3
assert all(not (x + 2 > x * x) for x in (-2, -1.5, -1))


@figure("s17-sgn-sqrt", size=(WIDE, 2.6), aspect="auto", alt="The graph of the square root of x plus 2, starting at minus 2 on the x-axis, and the line y equals x. They meet at the point 2, 2. A thick segment on the x-axis from minus 2 to 2 marks the solution. A grey brace under the axis from minus 2 to minus 1 marks the part that is lost by squaring.")
def sqrtfig(c):
    c.axes(-2.6, 3.6, -2.6, 3.2, xticks=[-2, -1, 1, 2, 3], yticks=[-2, -1, 1, 2, 3], grid=True,
           xticklabels=["", "", "1", "2", "3"], zero="")
    for x, pos in ((-2, "above left"), (-1, "above"), (0, "above left")):
        c.label((x, 0), f"{x}", pos=pos, size="footnotesize", gap=2.6)
    c.function(s, -2, 3.5, color="series1", n=400)
    c.function(lambda x: x, -2.5, 3.1, color="series2", dash="dashed")
    c.segment((-2, 0), (2, 0), color="series1", width=2.4)
    c.point((-2, 0), color="series1", r=2.2)
    c.point((2, 0), color="series1", hollow=True, r=2.2)
    c.point((2, 2), color="ink", r=2.0)
    c.brace((-1, -0.25), (-2, -0.25), color="muted")
    c.label((-1.5, -0.25), "\\text{lost by squaring}", pos="below", size="footnotesize", gap=6.2, halo=True)
    c.label((3.2, s(3.2)), "y = \\sqrt{x + 2}", pos="below", size="footnotesize", color="series1")
    c.label((3.0, 3.0), "y = x", pos="right", size="footnotesize", color="series2", gap=6)
