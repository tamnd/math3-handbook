"""S17, Chapter 5, fig:fcomp-range (03-fcomp-domain.md).

(a) y = 1/(x^2 + 1) with the dotted line y = 1; range (0, 1]. (b) y = sqrt(4 - x^2), upper half circle, range [0, 2].
"""
import math

from mhb.figlib import FULL, figure

F = lambda x: 1 / (x * x + 1)
G = lambda x: math.sqrt(max(0.0, 4 - x * x))
assert F(0) == 1 and all(0 < F(x) < 1 for x in (-3, -1, 0.5, 4)) and G(0) == 2 and G(2) == 0


@figure("s17-fcomp-range", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: a bell-shaped curve with its top at (0, 1) that comes close to the x-axis on both sides, below a dotted line y = 1. Right: the upper half of a circle with centre at the origin and radius 2, from (-2, 0) over (0, 2) to (2, 0).")
def rng(a, b):
    a.axes(-4.2, 4.2, -0.3, 1.5, xticks=[-4, -2, 2, 4], yticks=[1], yticklabels=[""], zero="")
    a.segment((-4.2, 1), (4.2, 1), color="muted", dash="dotted")
    a.function(F, -4.1, 4.1, color="ink")
    a.point((0, 1), "(0, 1)", pos="above right", size="footnotesize")
    a.caption = "one over a square plus 1"
    b.axes(-2.8, 2.8, -0.4, 2.6, xticks=[-2, -1, 1, 2], yticks=[1, 2], zero="", yticklabels=["1", ""])
    b.label((0, 2), "2", pos="above left", size="footnotesize", gap=2.6)
    b.arc((0, 0), 2, 0, 180, color="ink")
    b.point((-2, 0), color="ink")
    b.point((2, 0), color="ink")
    b.caption = "a root: half a circle"
