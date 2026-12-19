"""S17, Chapter 3, fig:eo-opening (index.md).

(a) y = x^2 with the mirror pair (-2, 4), (2, 4) joined by a dotted segment. (b) y = x^3 with the pair (-1.5, -3.375),
(1.5, 3.375) joined by a dotted segment through the origin.
"""
from mhb.figlib import FULL, figure

assert (-2) ** 2 == 2 ** 2 == 4 and (-1.5) ** 3 == -3.375


@figure("s17-eo-opening", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt="Left: the parabola y = x squared with two points at the same height on either side of the y-axis, joined by a dotted horizontal segment. Right: the cubic curve y = x cubed with two points on opposite sides of the origin, joined by a dotted segment through the origin.")
def opening(a, b):
    a.axes(-3, 3, -0.5, 6.5, xticks=[-2, -1, 1, 2], yticks=[2, 4, 6], yticklabels=["2", "", "6"])
    a.label((0, 4), "4", pos="left", size="footnotesize", gap=2.6, halo=True)
    a.function(lambda x: x * x, -2.5, 2.5, color="ink")
    a.segment((-2, 4), (2, 4), color="muted", dash="dotted")
    a.point((-2, 4), "(-2, 4)", pos="left", color="accent", size="footnotesize")
    a.point((2, 4), "(2, 4)", pos="right", color="accent", size="footnotesize")
    a.caption = "a mirror: $y = x^2$"
    b.axes(-2.2, 2.2, -5, 5, xticks=[-2, -1, 1, 2], yticks=[-4, -2, 2, 4], xticklabels=["-2", "", "1", "2"], zero="")
    b.label((-1, 0), "-1", pos="above", size="footnotesize", gap=2.6)
    b.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    b.function(lambda x: x ** 3, -1.7, 1.7, color="ink")
    b.segment((-1.5, -3.375), (1.5, 3.375), color="muted", dash="dotted")
    b.point((-1.5, -3.375), color="accent")
    b.point((1.5, 3.375), color="accent")
    b.point((0, 0), color="ink")
    b.caption = "a centre: $y = x^3$"
