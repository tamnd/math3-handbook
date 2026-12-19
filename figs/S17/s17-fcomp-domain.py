"""S17, Chapter 5, fig:fcomp-domain (03-fcomp-domain.md).

The parabola y = x^2 - 4 (dotted) and y = sqrt(x^2 - 4) (solid) for |x| >= 2, starting at (-2, 0) and (2, 0).
"""
import math

from mhb.figlib import WIDE, figure

h = lambda x: math.sqrt(x * x - 4)
assert h(2) == 0 and h(-2) == 0 and abs(h(3) - math.sqrt(5)) < 1e-12


@figure("s17-fcomp-domain", size=(WIDE, 2.6), aspect="auto", alt="A dotted parabola with its vertex at (0, -4) crosses the x-axis at -2 and 2. Two solid curves start at the points (-2, 0) and (2, 0) and rise to the left and to the right. There is no solid curve between -2 and 2.")
def domain(a):
    a.axes(-4.6, 4.6, -4.6, 5.2, xticks=[-4, -3, -2, -1, 1, 2, 3, 4], yticks=[-4, -2, 2, 4], yticklabels=["", "-2", "2", "4"],
           xticklabels=["-4", "-3", "", "-1", "1", "", "3", "4"])
    a.label((-2, 0), "-2", pos="below left", size="footnotesize", gap=2.6)
    a.label((2, 0), "2", pos="below right", size="footnotesize", gap=2.6)
    a.label((0, -4), "-4", pos="below left", size="footnotesize", gap=2.6)
    a.function(lambda x: x * x - 4, -2.9, 2.9, color="muted", dash="dotted")
    a.function(h, 2, 4.4, n=400, color="ink")
    a.function(h, -4.4, -2, n=400, color="ink")
    a.point((2, 0), color="ink")
    a.point((-2, 0), color="ink")
    a.label((4.4, h(4.4)), "y = \\sqrt{x^2 - 4}", pos="above left", size="footnotesize")
    a.label((0.4, -4.1), "y = x^2 - 4", pos="below right", color="muted", size="footnotesize")
