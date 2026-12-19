"""S17, Chapter 3, fig:eo-axis (05-eo-other-centres.md).

(a) y = x^2 - 4x + 1 with the axis x = 2 and the pairs (0, 1), (4, 1) and (1, -2), (3, -2).
(b) y = |x - 3| + 1 with the axis x = 3.
"""
from mhb.figlib import FULL, figure

f = lambda x: x * x - 4 * x + 1
assert f(0) == f(4) == 1 and f(1) == f(3) == -2 and f(2) == -3
g = lambda x: abs(x - 3) + 1


@figure("s17-eo-axis", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: a parabola with its lowest point at (2, -3) and a dashed vertical line x = 2; two pairs of points at equal heights lie on either side of the line. Right: a V-shaped graph with its corner at (3, 1) and a dashed vertical line x = 3.")
def axis(a, b):
    # the parabola runs left of the y-axis above y = 1, and the mirror line crosses the x-axis at 2: those labels go
    # to the other side
    a.axes(-0.8, 4.8, -3.6, 3.5, xticks=[1, 2, 3, 4], yticks=[-3, -2, -1, 1, 2, 3], xticklabels=["1", "", "3", "4"],
           yticklabels=["-3", "-2", "-1", "1", "", ""])
    a.label((2, 0), "2", pos="below right", size="footnotesize", gap=2.6)
    for t in (2, 3):
        a.label((0, t), f"{t}", pos="right", size="footnotesize", gap=2.6)
    a.function(f, -0.5, 4.5, color="ink", ymax=3.5)
    a.segment((2, -3.6), (2, 3.5), color="accent", dash="dashed")
    for p in [(0, 1), (4, 1), (1, -2), (3, -2)]:
        a.point(p, color="accent")
    a.segment((0, 1), (4, 1), color="muted", dash="dotted")
    a.segment((1, -2), (3, -2), color="muted", dash="dotted")
    a.caption = "$y = x^2 - 4x + 1$, mirror $x = 2$"
    b.axes(-0.5, 6.5, -0.5, 4.5, xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4],
           xticklabels=["1", "2", "", "4", "5", "6"])
    b.label((3, 0), "3", pos="below right", size="footnotesize", gap=2.6)
    b.function(g, 0, 6, color="ink")
    b.segment((3, -0.5), (3, 4.5), color="accent", dash="dashed")
    b.point((3, 1), color="ink")
    b.caption = "$y = |x - 3| + 1$, mirror $x = 3$"
