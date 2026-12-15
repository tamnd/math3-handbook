"""S15, Chapter 2, fig:surd-abs.

The graph of y = sqrt(x^2), which is the graph of y = |x|, and the dashed line y = x, which agrees with it only for
x >= 0.
"""
import math

from mhb.figlib import figure, style

for x in (-3, -1.5, 0, 2):
    assert math.sqrt(x * x) == abs(x)


@figure("s15-surd-abs", size=(3.1, 2.4), alt="A V-shaped graph with its corner at the origin, the graph of y equals root of x squared. A dashed line y = x goes through the origin and lies on the right arm of the V, but goes below the axis on the left.")
def absgraph(c):
    c.axes(-3.6, 3.6, -2.3, 3.6, xticks=[-3, -2, -1, 1, 2, 3], yticks=[-2, -1, 1, 2, 3])
    c.segment((-2.3, -2.3), (0, 0), color="muted", width=style.VECTOR, dash="dashed")
    c.function(lambda x: math.sqrt(x * x), -3.3, 3.3, n=200, color="accent")
    c.label((-2.9, 2.9), r"y = \sqrt{x^2}", pos="left", color="accent", size="footnotesize")
    c.label((-2.0, -2.0), "y = x", pos="right", color="muted", size="footnotesize")
