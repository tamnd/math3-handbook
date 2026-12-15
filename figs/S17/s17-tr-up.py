"""S17, Chapter 2, fig:tr-up (01-tr-up-down.md).

y = x^2 (solid), y = x^2 + 3 and y = x^2 - 2 (dashed), with the vertices (0, 0), (0, 3), (0, -2).
"""
import math

from mhb.figlib import WIDE, figure

f = lambda x: x * x
assert f(math.sqrt(2)) - 2 < 1e-12


@figure("s17-tr-up", size=(WIDE, 2.6), aspect="auto", alt="Three parabolas of the same shape opening upwards, with vertices at (0, 3), (0, 0) and (0, -2), one above the other.")
def up(a):
    a.axes(-3, 3, -2.6, 7.6, xticks=[-2, -1, 1, 2], yticks=[2, 4, 6])
    a.function(f, -2.7, 2.7, color="ink", ymax=7.5)
    a.function(lambda x: f(x) + 3, -2.1, 2.1, color="accent", dash="dashed", ymax=7.5)
    a.function(lambda x: f(x) - 2, -2.9, 2.9, color="accent", dash="dashed", ymax=7.5)
    a.point((0, 3), color="accent")
    a.point((0, 0), color="ink")
    a.point((0, -2), color="accent")
    a.label((-2.1, 7.41), "x^2 + 3", pos="left", size="footnotesize", color="accent")
    a.label((2.7, 7.29), "x^2", pos="right", size="footnotesize")
    a.label((2.9, 6.41), "x^2 - 2", pos="right", size="footnotesize", color="accent")
