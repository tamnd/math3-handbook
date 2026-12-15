"""S18, Chapter 7, fig:logd-slow (04-logd-graphs.md).

(a) y = log2 x for 0 < x <= 1100: it reaches 10 only at x = 1024. (b) Near the y-axis, 0 < x <= 1: it passes
(1/2, -1), (1/4, -2), (1/8, -3), (1/16, -4) and falls along the axis.
"""
import math

from mhb.figlib import FULL, figure

assert math.log2(1024) == 10 and math.log2(1 / 1024) == -10
NEAR = [(2.0 ** -k, -k) for k in range(1, 5)]
assert all(math.log2(x) == y for x, y in NEAR)


@figure("s18-logd-slow", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt="Left: the curve y = log base 2 of x for x from about 0 to 1100. It rises steeply near the y-axis and then very gently, reaching the height 10 only at x = 1024, where a point is marked. Right: the same curve for x from 0 to 1, falling from (1, 0) through (1/2, -1), (1/4, -2), (1/8, -3) and (1/16, -4), and running down along the y-axis.")
def fig(a, b):
    a.axes(0, 1150, -3, 11.5, xticks=[256, 512, 768, 1024], yticks=[-2, 2, 4, 6, 8, 10])
    a.function(math.log2, 2 ** -3, 1120, n=600, color="accent")
    a.point((1024, 10), r"(1024, 10)", pos="below left", size="footnotesize")
    a.segment((0, 10), (1024, 10), color="light", dash="dotted")
    a.caption = "far out, slowly up"
    b.axes(0, 1.1, -6.5, 1, xticks=[1], yticks=[-5, -4, -3, -2, -1])
    b.function(math.log2, 2 ** -6.5, 1.1, n=600, color="accent")
    b.point((1, 0))
    for x, y in NEAR:
        b.point((x, y), color="ink")
    b.label((0.5, -1), r"(\tfrac12, -1)", pos="below right", size="scriptsize")
    b.label((1 / 16, -4), r"(\tfrac1{16}, -4)", pos="right", size="scriptsize")
    b.caption = "near the y-axis, steeply down"
