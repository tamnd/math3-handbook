"""S17, Chapter 3, fig:eo-reciprocal (02-eo-odd.md).

(a) y = 1/x, two branches. (b) y = x^3 + 1 (solid) and its half turn y = -((-x)^3 + 1) = x^3 - 1 (dashed).
"""
from mhb.figlib import FULL, figure

g = lambda x: x ** 3 + 1
h = lambda x: -g(-x)
assert h(0) == -1 and h(2) == 7


@figure("s17-eo-reciprocal", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: the two branches of y = 1 over x, one in the first quadrant and one in the third. Right: the cubic y = x cubed plus 1 through (0, 1), and a dashed copy through (0, -1), its half turn about the origin.")
def reciprocal(a, b):
    a.axes(-3.5, 3.5, -3.5, 3.5, xticks=[-1, 1, 3], yticks=[-3, -1, 1, 3])
    a.function(lambda x: 1 / x, -3.5, -0.29, color="ink")
    a.function(lambda x: 1 / x, 0.29, 3.5, color="ink")
    a.point((1, 1), color="accent")
    a.point((-1, -1), color="accent")
    a.segment((-1, -1), (1, 1), color="muted", dash="dotted")
    a.caption = "$y = \\frac1x$ is odd"
    b.axes(-2.2, 2.2, -3.5, 3.5, xticks=[-2, -1, 1, 2], yticks=[-3, -1, 1, 3])
    b.function(g, -2, 2, color="ink", ymax=3.5)
    b.function(h, -2, 2, color="accent", dash="dashed", ymax=3.5)
    b.point((0, 1), "(0, 1)", pos="below right", color="ink", size="footnotesize")
    b.caption = "$y = x^3 + 1$ is not odd"
