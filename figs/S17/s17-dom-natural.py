"""S17, Chapter 1, fig:dom-natural (04-dom-domain.md).

(a) y = sqrt(3 - x) on [-5, 3], ending at (3, 0); the natural domain (-oo, 3] marked on the x-axis.
(b) y = 1/(x - 2): two branches; the dashed line x = 2 does not meet the graph; a hollow dot at 2 on the x-axis.
"""
import math

from mhb.figlib import FULL, figure

g = lambda x: math.sqrt(3 - x)
assert g(3) == 0 and g(-1) == 2
h = lambda x: 1 / (x - 2)


@figure("s17-dom-natural", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt="Left: a curve that comes from the upper left and falls to end at the point (3, 0); a thick ray on the x-axis runs from 3 to the left. Right: a curve in two pieces, one left of the dashed vertical line x = 2 and below the axis, one right of it and above; a hollow dot marks 2 on the x-axis.")
def natural(a, b):
    a.axes(-5.5, 5, -1, 3.5, xticks=[-4, -2, 2, 3, 4], yticks=[1, 2, 3], halo=True)
    a.function(g, -5.5, 3, color="ink")
    a.segment((-5.5, 0), (3, 0), color="accent", width=2.2)
    a.point((3, 0), color="accent", r=2.4)
    a.label((-4, g(-4)), r"y = \sqrt{3 - x}", pos="below", size="footnotesize")
    a.caption = r"domain $(-\infty, 3]$"
    b.axes(-2, 6, -4, 4, xticks=[-1, 1, 3, 4, 5], yticks=[-3, -1, 1, 3], xticklabels=["", "1", "3", "4", "5"], zero="", halo=True)
    b.label((-1, 0), "-1", pos="above", size="footnotesize", gap=2.6)
    b.label((0, 0), "0", pos="above left", size="footnotesize", gap=2.6)
    b.function(h, -2, 1.75, color="ink", ymax=4)
    b.function(h, 2.25, 6, color="ink", ymax=4)
    b.segment((2, -4), (2, 4), color="muted", dash="dashed")
    b.point((2, 0), "2", pos="below right", color="accent", hollow=True, r=2.4, size="footnotesize")
    b.label((4, h(4)), r"y = \frac{1}{x - 2}", pos="above right", size="footnotesize")
    b.caption = "domain: all $x \\ne 2$"
