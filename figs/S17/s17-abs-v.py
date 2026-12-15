"""S17, Chapter 4, fig:abs-v (02-abs-graphs.md).

y = |x| (solid) and the other halves of y = x and y = -x (dotted).
"""
from mhb.figlib import WIDE, figure

assert all(abs(x) == (x if x >= 0 else -x) for x in [-2, -0.5, 0, 1, 3])


@figure("s17-abs-v", size=(WIDE, 2.4), aspect="auto", alt="A V-shaped graph with its corner at the origin, made of the right half of the line y = x and the left half of the line y = -x; the other halves of the two lines are dotted below the x-axis.")
def v(a):
    a.axes(-3.2, 3.2, -2.5, 3.2, xticks=[-3, -2, -1, 1, 2, 3], yticks=[-2, -1, 1, 2, 3])
    a.segment((-3, 3), (0, 0), color="ink")
    a.segment((0, 0), (3, 3), color="ink")
    a.segment((0, 0), (2.5, -2.5), color="muted", dash="dotted")
    a.segment((-2.5, -2.5), (0, 0), color="muted", dash="dotted")
    a.label((3, 3), "y = x", pos="right", size="footnotesize")
    a.label((-3, 3), "y = -x", pos="left", size="footnotesize")
    a.point((0, 0), color="accent")
