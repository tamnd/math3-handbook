"""S17, Chapter 6, fig:finv-restrict (04-finv-restrict.md).

(a) y = x^2 on [0, 2] (solid) and y = sqrt(x) on [0, 4] (dashed).
(b) y = x^2 on [-2, 0] (solid) and y = -sqrt(x) on [0, 4] (dashed). y = x dotted in both.
"""
import math

from mhb.figlib import FULL, figure

assert math.sqrt(4) == 2 and (-math.sqrt(4)) ** 2 == 4


@figure("s17-finv-restrict", size=(FULL, 2.9), panels=2, share=False, aspect="equal", alt="Left: the right half of the parabola y = x squared, from the origin to (2, 4), and the dashed curve y = square root of x from the origin to (4, 2), mirror images in the dotted line y = x. Right: the left half of the parabola, from (-2, 4) to the origin, and the dashed curve y = minus the square root of x from the origin to (4, -2).")
def restrict(a, b):
    a.axes(-2.6, 4.6, -2.6, 4.6, xticks=[-2, 2, 4], yticks=[-2, 2, 4], zero="")
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    a.segment((-2.4, -2.4), (4.4, 4.4), color="muted", dash="dotted")
    a.function(lambda x: x * x, 0, 2, color="ink")
    a.function(math.sqrt, 0, 4, n=400, color="accent", dash="dashed")
    a.point((2, 4), "(2, 4)", pos="left", size="footnotesize")
    a.point((4, 2), "(4, 2)", pos="below", color="accent", size="footnotesize")
    a.label((2.2, math.sqrt(2.2)), "y = \\sqrt{x}", pos="below right", color="accent", size="footnotesize")
    a.caption = "the right half"
    b.axes(-2.6, 4.6, -2.6, 4.6, xticks=[-2, 2, 4], yticks=[-2, 2, 4], zero="")
    b.segment((-2.4, -2.4), (4.4, 4.4), color="muted", dash="dotted")
    b.function(lambda x: x * x, -2, 0, color="ink")
    b.function(lambda x: -math.sqrt(x), 0, 4, n=400, color="accent", dash="dashed")
    b.point((-2, 4), "(-2, 4)", pos="right", size="footnotesize")
    b.point((4, -2), "(4, -2)", pos="above", color="accent", size="footnotesize")
    b.label((2.5, -math.sqrt(2.5)), "y = -\\sqrt{x}", pos="below left", color="accent", size="footnotesize")
    b.caption = "the left half"
