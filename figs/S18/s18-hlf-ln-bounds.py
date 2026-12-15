"""S18, Chapter 10, fig:hlf-ln-bounds (03-hlf-rule-of-70.md).

On r in [-0.6, 1.5]: y = r (above), y = ln(1 + r), y = r / (1 + r) (below). All pass through (0, 0).
"""
import math

from mhb.figlib import FULL, figure

R = [-0.6 + 0.01 * k for k in range(211)]
assert all(r / (1 + r) < math.log(1 + r) < r for r in R if abs(r) > 1e-9)


@figure("s18-hlf-ln-bounds", size=(FULL * 0.8, 2.4), aspect="auto", alt="Three graphs through the origin for r from -0.6 to 1.5: the line y = r on top, the curve y = ln(1 + r) in the middle, and the curve y = r / (1 + r) below. Near the origin the three graphs nearly agree.")
def fig(c):
    c.axes(-0.6, 1.6, -1.6, 1.6, xlabel="r", ylabel="y", xticks=[-0.5, 0.5, 1, 1.5], yticks=[-1.5, -1, -0.5, 0.5, 1, 1.5])
    c.function(lambda r: r, -0.6, 1.5, color="series2")
    c.function(lambda r: math.log(1 + r), -0.6, 1.5, color="series1")
    c.function(lambda r: r / (1 + r), -0.6, 1.5, color="series3")
    c.label((1.5, 1.5), "y = r", pos="right", size="footnotesize", color="series2")
    c.label((1.5, math.log(2.5)), r"y = \ln(1 + r)", pos="right", size="footnotesize", color="series1")
    c.label((1.5, 0.6), r"y = \frac{r}{1 + r}", pos="below right", size="footnotesize", color="series3")
