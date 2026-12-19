"""S17, Chapter 3, fig:eo-powers (03-eo-algebra.md).

(a) y = x^2 (solid) and y = x^4 (dashed). (b) y = x (solid) and y = x^3 (dashed). All pass through (1, 1).
"""
from mhb.figlib import FULL, figure

assert 1 ** 2 == 1 ** 3 == 1 ** 4 == 1


@figure("s17-eo-powers", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: the curves y = x squared and y = x to the fourth, both symmetric in the y-axis and meeting at (-1, 1), (0, 0) and (1, 1). Right: the line y = x and the curve y = x cubed, both symmetric about the origin, meeting at (-1, -1), (0, 0) and (1, 1).")
def powers(a, b):
    a.axes(-1.6, 1.6, -0.3, 2.6, xticks=[-1, 1], yticks=[1, 2])
    a.function(lambda x: x * x, -1.55, 1.55, color="ink")
    a.function(lambda x: x ** 4, -1.25, 1.25, color="accent", dash="dashed")
    a.label((1.5, 2.25), "x^2", pos="right", size="footnotesize")
    a.label((1.22, 2.2), "x^4", pos="left", size="footnotesize", color="accent")
    a.point((1, 1), color="ink")
    a.caption = "even powers"
    b.axes(-1.6, 1.6, -2.6, 2.6, xticks=[-1, 1], yticks=[-2, -1, 1, 2], zero="")
    b.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    b.function(lambda x: x, -1.55, 1.55, color="ink")
    b.function(lambda x: x ** 3, -1.35, 1.35, color="accent", dash="dashed")
    b.label((1.55, 1.55), "x", pos="right", size="footnotesize")
    b.label((1.35, 2.46), "x^3", pos="left", size="footnotesize", color="accent")
    b.point((1, 1), color="ink")
    b.caption = "odd powers"
