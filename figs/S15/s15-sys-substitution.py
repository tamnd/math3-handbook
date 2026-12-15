"""S15, Chapter 12, fig:sys-substitution (01-sys-substitution.md).

The parabola y = x^2 and the line y = x + 2 meet at (-1, 1) and (2, 4). Dashed segments drop from the common points
to the roots -1 and 2 on the x-axis.
"""
from mhb.figlib import WIDE, figure

assert all(x * x == x + 2 for x in (-1, 2))


@figure("s15-sys-substitution", size=(WIDE, 2.4), aspect="auto", alt="An upward parabola through the origin and a rising line. They cross at (-1, 1) and (2, 4). Dashed vertical segments go down from these points to -1 and 2 on the x-axis.")
def substitution(c):
    c.axes(-3, 3.5, -1, 7, xticks=[-2, -1, 1, 2, 3], yticks=[2, 4, 6], grid=True)
    c.function(lambda x: x * x, -2.6, 2.6, color="ink")
    c.function(lambda x: x + 2, -3, 3.4, color="accent")
    for x in (-1, 2):
        c.segment((x, 0), (x, x * x), color="muted", dash="dashed")
    c.point((-1, 1), "(-1, 1)", pos="left", color="accent")
    c.point((2, 4), "(2, 4)", pos="right", color="accent")
    c.label((-2.5, 6.25), "y = x^2", pos="right", size="footnotesize")
    c.label((3.2, 5.2), "y = x + 2", pos="below right", size="footnotesize", color="accent")
