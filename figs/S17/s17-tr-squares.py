"""S17, Chapter 2, fig:tr-squares (03-tr-stretch.md).

(a) y = x^2 (solid) and y = (2x)^2 = 4x^2 (dashed). (b) y = sqrt x (solid) and y = sqrt(4x) = 2 sqrt x (dashed).
"""
import math

from mhb.figlib import FULL, figure

assert all(abs((2 * x) ** 2 - 4 * x * x) < 1e-12 for x in [-1.5, 0.3, 2])
assert all(abs(math.sqrt(4 * x) - 2 * math.sqrt(x)) < 1e-12 for x in [0, 0.5, 3])


@figure("s17-tr-squares", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt="Left: the parabola y = x squared and a dashed narrower parabola y = 4x squared. Right: the square root curve and a dashed curve twice as high.")
def squares(a, b):
    a.axes(-2.5, 2.5, -0.4, 5, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4])
    a.function(lambda x: x * x, -2.2, 2.2, color="ink")
    a.function(lambda x: 4 * x * x, -1.1, 1.1, color="accent", dash="dashed")
    a.label((-1.1, 4.84), "(2x)^2 = 4x^2", pos="above", size="footnotesize", color="accent")
    a.label((2.2, 4.84), "x^2", pos="right", size="footnotesize")
    a.caption = "$y = x^2$ and $y = (2x)^2$"
    b.axes(0, 6.5, -0.4, 5.6, xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4, 5])
    b.function(math.sqrt, 0, 6.5, n=400, color="ink")
    b.function(lambda x: 2 * math.sqrt(x), 0, 6.5, n=400, color="accent", dash="dashed")
    b.label((4.5, 2 * math.sqrt(4.5)), "\\sqrt{4x} = 2\\sqrt x", pos="above left", size="footnotesize", color="accent")
    b.label((5, math.sqrt(5)), "\\sqrt x", pos="below right", size="footnotesize")
    b.caption = "$y = \\sqrt x$ and $y = \\sqrt{4x}$"
