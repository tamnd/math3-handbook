"""S18, Chapter 6, fig:enum-above (04-enum-natural-exp.md).

y = e^x above its tangent y = 1 + x, for x in [-2.5, 1.4].
"""
import math

from mhb.figlib import FULL, figure

assert all(math.exp(x) > 1 + x for x in [k / 10 for k in range(-25, 15)] if x != 0)


@figure("s18-enum-above", size=(FULL * 0.75, 2.3), aspect="equal", alt="The curve y = e to the x for x from -2.5 to 1.4, and the straight line y = 1 + x. The line touches the curve at (0, 1) and lies below it everywhere else; on the left the line goes below the x-axis while the curve stays above it.")
def fig(c):
    c.axes(-2.5, 1.6, -1.5, 4.1, xlabel=r"x", ylabel=r"y", xticks=[-2, -1, 1], yticks=[-1, 1, 2, 3, 4])
    c.function(math.exp, -2.5, 1.4, color="series1")
    c.function(lambda x: 1 + x, -2.5, 1.6, color="series2", dash="dashed")
    c.label((1.4, math.exp(1.4)), r"y = e^x", pos="left", color="series1", size="footnotesize")
    c.label((1.6, 2.6), r"y = 1 + x", pos="below right", color="series2", size="footnotesize")
    c.point((0, 1), label=r"(0, 1)", pos="above left")
