"""S19, Chapter 10, fig:dha-squares (02-dha-half.md).

y = cos^2 x and y = sin^2 x on [0, 2 pi]: waves of period pi about the line y = 1/2 with amplitude 1/2,
cos^2 x = (1 + cos 2x)/2 and sin^2 x = (1 - cos 2x)/2.
"""
import math

from mhb.figlib import FULL, figure

xs = [k * 0.1 for k in range(63)]
assert all(abs(math.cos(x) ** 2 - (1 + math.cos(2 * x)) / 2) < 1e-12 for x in xs)
assert all(abs(math.sin(x) ** 2 - (1 - math.cos(2 * x)) / 2) < 1e-12 for x in xs)
assert all(abs(math.cos(x + math.pi) ** 2 - math.cos(x) ** 2) < 1e-12 for x in xs)


@figure("s19-dha-squares", size=(FULL, 2.0), aspect="auto", alt="The graphs of y = cos squared x and y = sin squared x from 0 to 2 pi. Both are waves between 0 and 1 about the dashed line y = one half, with the period pi. Where one is at 1 the other is at 0, and they cross at the height one half.")
def squares(c):
    c.axes(-0.2, 2 * math.pi + 0.3, -0.2, 1.25, xticks=[math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi],
           xticklabels=["\\tfrac{\\pi}{2}", "\\pi", "\\tfrac{3\\pi}{2}", "2\\pi"], yticks=[0.5, 1],
           yticklabels=["\\tfrac12", "1"])
    c.segment((0, 0.5), (2 * math.pi, 0.5), color="muted", dash="dashed")
    c.function(lambda x: math.cos(x) ** 2, 0, 2 * math.pi, color="ink")
    c.function(lambda x: math.sin(x) ** 2, 0, 2 * math.pi, color="accent")
    c.label((0.05, 1.0), "\\cos^2 x", pos="above right", size="footnotesize")
    c.label((math.pi / 2, 1.0), "\\sin^2 x", pos="above right", color="accent", size="footnotesize")
